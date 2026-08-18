from db import (
    create_tables,
    get_connection,
    save_preference,
    save_teacher_evaluation,
)


DUMMY_DATA = {
    "dummy01@test.com": {
        "major_name": "컴퓨터공학과",
        "job_title": "Backend Developer",
        "career_keywords": "Python, FastAPI, REST API, SQL, Docker",
        "python_level": "상",
        "ml_level": "중",
        "domain_1": "개발 / DevOps",
        "domain_2": "기업업무 / ERP",
        "python_teacher": "상",
        "ml_teacher": "중",
        "preferred_email": "dummy04@test.com",
    },

    "dummy02@test.com": {
        "major_name": "기계공학과",
        "job_title": "생산기술 엔지니어",
        "career_keywords": "공정 개선, 설비 관리, 생산 데이터 분석",
        "python_level": "중",
        "ml_level": "하",
        "domain_1": "제조 / 스마트팩토리",
        "domain_2": "물류 / 커머스",
        "python_teacher": "중",
        "ml_teacher": "하",
        "preferred_email": "dummy07@test.com",
    },

    "dummy03@test.com": {
        "major_name": "경영학과",
        "job_title": "서비스 기획자",
        "career_keywords": "서비스 기획, 고객 분석, 요구사항 정의",
        "python_level": "하",
        "ml_level": "하",
        "domain_1": "금융 / FinTech",
        "domain_2": "기업업무 / ERP",
        "python_teacher": "하",
        "ml_teacher": "중",
        "preferred_email": "dummy06@test.com",
    },

    "dummy04@test.com": {
        "major_name": "소프트웨어공학과",
        "job_title": "Software Engineer",
        "career_keywords": "Python, Backend, API, Git, Docker, Cloud",
        "python_level": "상",
        "ml_level": "중",
        "domain_1": "개발 / DevOps",
        "domain_2": "콘텐츠 / 미디어",
        "python_teacher": "상",
        "ml_teacher": "상",
        "preferred_email": "dummy01@test.com",
    },

    "dummy05@test.com": {
        "major_name": "산업공학과",
        "job_title": "Data Engineer",
        "career_keywords": "SQL, ETL, Data Pipeline, Airflow, Database",
        "python_level": "중",
        "ml_level": "중",
        "domain_1": "물류 / 커머스",
        "domain_2": "제조 / 스마트팩토리",
        "python_teacher": "중",
        "ml_teacher": "중",
        "preferred_email": "dummy02@test.com",
    },

    "dummy06@test.com": {
        "major_name": "데이터사이언스학과",
        "job_title": "Data Scientist",
        "career_keywords": "Python, Machine Learning, Pandas, Scikit-learn, 통계",
        "python_level": "상",
        "ml_level": "상",
        "domain_1": "금융 / FinTech",
        "domain_2": "교육 / EdTech",
        "python_teacher": "상",
        "ml_teacher": "상",
        "preferred_email": "dummy03@test.com",
    },

    "dummy07@test.com": {
        "major_name": "전자공학과",
        "job_title": "QA Engineer",
        "career_keywords": "소프트웨어 테스트, 품질관리, 자동화 테스트",
        "python_level": "중",
        "ml_level": "하",
        "domain_1": "제조 / 스마트팩토리",
        "domain_2": "개발 / DevOps",
        "python_teacher": "중",
        "ml_teacher": "중",
        "preferred_email": "dummy02@test.com",
    },

    "dummy08@test.com": {
        "major_name": "국어국문학과",
        "job_title": "콘텐츠 기획자",
        "career_keywords": "콘텐츠 기획, 문서 작성, 사용자 인터뷰",
        "python_level": "하",
        "ml_level": "하",
        "domain_1": "콘텐츠 / 미디어",
        "domain_2": "교육 / EdTech",
        "python_teacher": "하",
        "ml_teacher": "하",
        "preferred_email": None,
    },

    "dummy09@test.com": {
        "major_name": "정보통신공학과",
        "job_title": "Cloud Engineer",
        "career_keywords": "Cloud, Linux, Docker, Kubernetes, API, Python",
        "python_level": "중",
        "ml_level": "중",
        "domain_1": "개발 / DevOps",
        "domain_2": "기업업무 / ERP",
        "python_teacher": "상",
        "ml_teacher": "중",
        "preferred_email": "dummy01@test.com",
    },
}


def get_student_by_email(email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE email = ?",
        (email,),
    )

    row = cursor.fetchone()
    conn.close()

    if row is None:
        return None

    return dict(row)


def update_dummy_profile(email, data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE students
        SET
            major_name = ?,
            job_title = ?,
            career_keywords = ?,
            python_level = ?,
            ml_level = ?,
            domain_1 = ?,
            domain_2 = ?
        WHERE email = ?
        """,
        (
            data["major_name"],
            data["job_title"],
            data["career_keywords"],
            data["python_level"],
            data["ml_level"],
            data["domain_1"],
            data["domain_2"],
            email,
        ),
    )

    conn.commit()
    conn.close()


def seed_demo_data():
    create_tables()

    # 1. 프로필 + 교사 평가
    for email, data in DUMMY_DATA.items():
        student = get_student_by_email(email)

        if student is None:
            print(f"[SKIP] 학생 없음: {email}")
            continue

        update_dummy_profile(
            email,
            data,
        )

        save_teacher_evaluation(
            student_id=student["id"],
            python_teacher=data["python_teacher"],
            ml_teacher=data["ml_teacher"],
        )

    # 2. 선호학생
    for email, data in DUMMY_DATA.items():
        student = get_student_by_email(email)

        if student is None:
            continue

        preferred_email = data["preferred_email"]

        # 명시적으로 선호학생 없음
        if preferred_email is None:
            save_preference(
                student["id"],
                None,
            )
            continue

        preferred_student = get_student_by_email(
            preferred_email
        )

        if preferred_student is None:
            print(
                f"[SKIP] 선호 대상 없음: "
                f"{email} -> {preferred_email}"
            )
            continue

        save_preference(
            student["id"],
            preferred_student["id"],
        )

    print("Demo 데이터 입력 완료")


if __name__ == "__main__":
    seed_demo_data()