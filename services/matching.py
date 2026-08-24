import math

from services.classifier import (
    classify_career,
    classify_major,
)


# Baseline Weights
# Skill : 1.0 / Major : 0.5 / Career : 0.5 / Fill : 0.1
SKILL_WEIGHT = 1.0
MAJOR_WEIGHT = 0.5
CAREER_WEIGHT = 0.5
FILL_WEIGHT = 0.1

# 실험용 Cost Trace
TRACE_ENABLED = False
TRACE_TARGET_IDS = {"5367"}

# Greedy 배치 순서 확인
TRACE_SELECTION_ENABLED = False

LEVEL_SCORE = {
    "상": 3,
    "중": 2,
    "하": 1,
}


def calculate_team_sizes(student_count, preferred_team_size):
    if student_count <= 0 or preferred_team_size <= 0:
        return []

    team_count = math.ceil(
        student_count / preferred_team_size
    )

    base_size = student_count // team_count
    remainder = student_count % team_count

    return [
        base_size + (1 if index < remainder else 0)
        for index in range(team_count)
    ]


def _effective_level(student, teacher_key, self_key):
    teacher_level = student.get(teacher_key)

    if teacher_level in LEVEL_SCORE:
        return teacher_level, "교사"

    return student[self_key], "자기"


def _prepare_student(student):
    student = dict(student)

    python_level, python_source = _effective_level(
        student,
        "python_teacher",
        "python_level",
    )

    ml_level, ml_source = _effective_level(
        student,
        "ml_teacher",
        "ml_level",
    )

    student["effective_python_level"] = python_level
    student["effective_ml_level"] = ml_level
    student["python_source"] = python_source
    student["ml_source"] = ml_source

    student["python_score"] = LEVEL_SCORE[python_level]
    student["ml_score"] = LEVEL_SCORE[ml_level]

    student["major_flag"] = (
        1
        if classify_major(student["major_name"]) == "전공"
        else 0
    )

    student["career_flag"] = (
        1
        if classify_career(
            student["job_title"],
            student["career_keywords"],
        ) == "유관경력 있음"
        else 0
    )

    return student


def _create_empty_teams(team_sizes):
    return [
        {
            "team_number": index + 1,
            "capacity": capacity,
            "members": [],
            "python_total": 0,
            "ml_total": 0,
            "major_count": 0,
            "career_count": 0,
        }
        for index, capacity in enumerate(team_sizes)
    ]


def _placement_cost(
    team,
    unit,
    global_skill_avg,
    global_major_ratio,
    global_career_ratio,
):
    new_count = (
        len(team["members"]) + len(unit)
    )

    python_total = (
        team["python_total"]
        + sum(
            member["python_score"]
            for member in unit
        )
    )

    ml_total = (
        team["ml_total"]
        + sum(
            member["ml_score"]
            for member in unit
        )
    )

    major_count = (
        team["major_count"]
        + sum(
            member["major_flag"]
            for member in unit
        )
    )

    career_count = (
        team["career_count"]
        + sum(
            member["career_flag"]
            for member in unit
        )
    )

    new_skill_avg = (
        python_total + ml_total
    ) / new_count

    new_major_ratio = (
        major_count / new_count
    )

    new_career_ratio = (
        career_count / new_count
    )

    fill_ratio = (
        new_count / team["capacity"]
    ) # Fill Cost로 사용

    skill_cost = abs(
        new_skill_avg - global_skill_avg
    )

    major_cost = abs(
        new_major_ratio
        - global_major_ratio
    )

    career_cost = abs(
        new_career_ratio
        - global_career_ratio
    )
    
    # fill_cost는 fill_ratio로 계산 (fill_cost = fill_ratio)

    skill_weighted = SKILL_WEIGHT * skill_cost
    major_weighted = MAJOR_WEIGHT * major_cost
    career_weighted = CAREER_WEIGHT * career_cost
    fill_weighted = FILL_WEIGHT * fill_ratio

    total_cost = (
        skill_weighted
        + major_weighted
        + career_weighted
        + fill_weighted
    )
    
    # 실험용 Trace
    unit_ids = {
        str(student["anonymous_number"])
        for student in unit
    }

    if TRACE_ENABLED and unit_ids & TRACE_TARGET_IDS:
        ids_text = ", ".join(
            f"#{student['anonymous_number']}"
            for student in unit
        )

        print(
            f"[COST TRACE] {ids_text}"
            f" | 후보 {team['team_number']}조"
            f" | Skill={skill_cost:.4f} × {SKILL_WEIGHT} = {skill_weighted:.4f}"
            f" | Major={major_cost:.4f} × {MAJOR_WEIGHT} = {major_weighted:.4f}"
            f" | Career={career_cost:.4f} × {CAREER_WEIGHT} = {career_weighted:.4f}"
            f" | Fill={fill_ratio:.4f} × {FILL_WEIGHT} = {fill_weighted:.4f}"
            f" | TOTAL={total_cost:.4f}"
        )

    return total_cost


def _add_unit(team, unit):
    team["members"].extend(unit)

    team["python_total"] += sum(
        member["python_score"]
        for member in unit
    )

    team["ml_total"] += sum(
        member["ml_score"]
        for member in unit
    )

    team["major_count"] += sum(
        member["major_flag"]
        for member in unit
    )

    team["career_count"] += sum(
        member["career_flag"]
        for member in unit
    )


def create_teams(
    students,
    mutual_pairs,
    preferred_team_size,
):
    prepared_students = [
        _prepare_student(student)
        for student in students
    ]

    if not prepared_students:
        return {
            "teams": [],
            "split_mutual_pairs": [],
        }

    student_map = {
        student["id"]: student
        for student in prepared_students
    }

    partner_map = {}

    for pair in mutual_pairs:
        student_1_id = pair["student_1_id"]
        student_2_id = pair["student_2_id"]

        partner_map[student_1_id] = student_2_id
        partner_map[student_2_id] = student_1_id

    for student in prepared_students:
        student["mutual_partner_id"] = (
            partner_map.get(
                student["id"]
            )
        )

    team_sizes = calculate_team_sizes(
        len(prepared_students),
        preferred_team_size,
    )

    teams = _create_empty_teams(
        team_sizes
    )

    global_skill_avg = sum(
        student["python_score"]
        + student["ml_score"]
        for student in prepared_students
    ) / len(prepared_students)

    global_major_ratio = sum(
        student["major_flag"]
        for student in prepared_students
    ) / len(prepared_students)

    global_career_ratio = sum(
        student["career_flag"]
        for student in prepared_students
    ) / len(prepared_students)

    pair_units = []
    pair_student_ids = set()

    for pair in mutual_pairs:
        student_1 = student_map.get(
            pair["student_1_id"]
        )

        student_2 = student_map.get(
            pair["student_2_id"]
        )

        if (
            student_1 is None
            or student_2 is None
        ):
            continue

        pair_units.append(
            [
                student_1,
                student_2,
            ]
        )

        pair_student_ids.add(
            student_1["id"]
        )

        pair_student_ids.add(
            student_2["id"]
        )

    pair_units.sort(
        key=lambda unit: sum(
            member["python_score"]
            + member["ml_score"]
            for member in unit
        ),
        reverse=True,
    )

    split_mutual_pairs = []
    remaining_singles = []

    # 1. 상호선택 Pair 우선 배치
    for unit in pair_units:
        eligible_teams = [
            team
            for team in teams
            if (
                team["capacity"]
                - len(team["members"])
                >= len(unit)
            )
        ]

        if not eligible_teams:
            split_mutual_pairs.append(
                (
                    unit[0]["anonymous_number"],
                    unit[1]["anonymous_number"],
                )
            )

            remaining_singles.extend(unit)
            continue

        best_team = min(
            eligible_teams,
            key=lambda team: _placement_cost(
                team,
                unit,
                global_skill_avg,
                global_major_ratio,
                global_career_ratio,
            ),
        )
        
        if TRACE_ENABLED:
            unit_ids = {
                str(student["anonymous_number"])
                for student in unit
            }

            if unit_ids & TRACE_TARGET_IDS:
                ids_text = ", ".join(
                    f"#{student['anonymous_number']}"
                    for student in unit
                )
                print(
                    f"[SELECTED] {ids_text} -> {best_team['team_number']}조"
                )
        
        if TRACE_SELECTION_ENABLED:
            ids_text = ", ".join(
                f"#{student['anonymous_number']}"
                for student in unit
            )

            print(
                f"[SELECTED ALL] {ids_text} -> {best_team['team_number']}조"
            )

        _add_unit(
            best_team,
            unit,
        )

    # 2. 상호선택이 없는 학생
    for student in prepared_students:
        if (
            student["id"]
            not in pair_student_ids
        ):
            remaining_singles.append(
                student
            )

    # 기술점수가 높은 학생부터 균형 배치
    remaining_singles.sort(
        key=lambda student: (
            student["python_score"]
            + student["ml_score"]
        ),
        reverse=True,
    )

    for student in remaining_singles:
        eligible_teams = [
            team
            for team in teams
            if (
                len(team["members"])
                < team["capacity"]
            )
        ]

        best_team = min(
            eligible_teams,
            key=lambda team: _placement_cost(
                team,
                [student],
                global_skill_avg,
                global_major_ratio,
                global_career_ratio,
            ),
        )
        
        if TRACE_SELECTION_ENABLED:
            print(
                f"[SELECTED ALL] #{student['anonymous_number']} -> {best_team['team_number']}조"
            )

        _add_unit(
            best_team,
            [student],
        )

    return {
        "teams": teams,
        "split_mutual_pairs":
            split_mutual_pairs,
    }