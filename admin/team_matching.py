import streamlit as st

from db import (
    get_all_students_with_teacher_evaluation,
    get_mutual_pairs,
)
from services.matching import (
    create_teams,
)


def render_team_matching():
    st.subheader("조편성")

    students = (
        get_all_students_with_teacher_evaluation()
    )

    student_count = len(students)

    st.write(
        f"현재 학생 수: "
        f"**{student_count}명**"
    )

    st.info(
        "Prototype 기준: "
        "상호선택 Pair 우선 → "
        "Python·ML/DL 역량 균형 → "
        "전공·유관경력 분산"
    )

    st.caption(
        "교사 평가가 있으면 교사 평가를 사용하고, "
        "없으면 학생 자기평가를 사용합니다. "
        "관심분야·경력 키워드 유사도는 향후 기능입니다."
    )

    if student_count < 2:
        st.warning(
            "조편성을 위해 최소 2명의 "
            "학생이 필요합니다."
        )
        return

    team_size = st.number_input(
        "희망 팀당 인원",
        min_value=2,
        max_value=min(
            10,
            student_count,
        ),
        value=min(
            4,
            student_count,
        ),
        step=1,
    )

    if st.button(
        "조편성 실행",
        type="primary",
        use_container_width=True,
    ):
        result = create_teams(
            students=students,
            mutual_pairs=get_mutual_pairs(),
            preferred_team_size=int(
                team_size
            ),
        )

        st.session_state[
            "team_matching_result"
        ] = result

    result = st.session_state.get(
        "team_matching_result"
    )

    if result is None:
        return

    split_pairs = result[
        "split_mutual_pairs"
    ]

    if split_pairs:
        pair_text = ", ".join(
            f"#{number_1} ↔ #{number_2}"
            for number_1, number_2
            in split_pairs
        )

        st.warning(
            "팀 정원 때문에 일부 상호선택 Pair를 "
            "같은 팀에 유지하지 못했습니다: "
            f"{pair_text}"
        )

    for team in result["teams"]:
        member_count = len(
            team["members"]
        )

        if member_count == 0:
            continue

        python_avg = (
            team["python_total"]
            / member_count
        )

        ml_avg = (
            team["ml_total"]
            / member_count
        )

        st.markdown(
            f"### {team['team_number']}조 "
            f"({member_count}명)"
        )

        st.caption(
            f"Python 평균 {python_avg:.2f} / "
            f"ML/DL 평균 {ml_avg:.2f} / "
            f"전공 {team['major_count']}명 / "
            f"유관경력 {team['career_count']}명"
        )

        member_ids = {
            member["id"]
            for member in team["members"]
        }

        rows = []

        for member in team["members"]:
            partner_id = member[
                "mutual_partner_id"
            ]

            mutual_status = ""

            if (
                partner_id is not None
                and partner_id in member_ids
            ):
                mutual_status = "상호선택"

            rows.append(
                {
                    "익명번호":
                        f"#{member['anonymous_number']}",

                    "이름":
                        member["name"],

                    "Python":
                        (
                            f"{member['effective_python_level']} "
                            f"({member['python_source']})"
                        ),

                    "ML/DL":
                        (
                            f"{member['effective_ml_level']} "
                            f"({member['ml_source']})"
                        ),

                    "전공":
                        (
                            "전공"
                            if member["major_flag"]
                            else "비전공"
                        ),

                    "유관경력":
                        (
                            "있음"
                            if member["career_flag"]
                            else "없음"
                        ),

                    "관심 1순위":
                        member["domain_1"],

                    "상호선택":
                        mutual_status,
                }
            )

        st.dataframe(
            rows,
            use_container_width=True,
            hide_index=True,
        )