from db import (
    get_connection,
    get_student_count,
    save_preference,
    save_student,
    save_teacher_evaluation,
)


STUDENTS = [
    {
        "name": "가상학생01",
        "email": "dummy01@test.com",
        "major_name": "컴퓨터공학과",
        "job_title": "Backend Developer",
        "career_keywords": "Python, FastAPI, SQL, Docker",
        "python_level": "상",
        "ml_level": "중",
        "domain_1": "개발 / DevOps",
        "domain_2": "기업업무 / ERP",
        "teacher": ("상", "중"),
    },
    {
        "name": "가상학생02",
        "email": "dummy02@test.com",
        "major_name": "기계공학과",
        "job_title": "생산기술 엔지니어",
        "career_keywords": "공정 개선, 설비 관리, 생산 데이터 분석",
        "python_level": "중",
        "ml_level": "하",
        "domain_1": "제조 / 스마트팩토리",
        "domain_2": "물류 / 커머스",
        "teacher": ("중", "하"),
    },
    {
        "name": "가상학생03",
        "email": "dummy03@test.com",
        "major_name": "경영학과",
        "job_title": "서비스 기획자",
        "career_keywords": "서비스 기획, 고객 분석, 요구사항 정의",
        "python_level": "하",
        "ml_level": "하",
        "domain_1": "금융 / FinTech",
        "domain_2": "기업업무 / ERP",
        "teacher": ("하", "중"),
    },
    {
        "name": "가상학생04",
        "email": "dummy04@test.com",
        "major_name": "소프트웨어공학과",
        "job_title": "Software Engineer",
        "career_keywords": "Python, Backend, API, Git, Docker, Cloud",
        "python_level": "상",
        "ml_level": "중",
        "domain_1": "개발 / DevOps",
        "domain_2": "콘텐츠 / 미디어",
        "teacher": ("상", "상"),
    },
    {
        "name": "가상학생05",
        "email": "dummy05@test.com",
        "major_name": "산업공학과",
        "job_title": "Data Engineer",
        "career_keywords": "SQL, ETL, Data Pipeline, Airflow, Database",
        "python_level": "중",
        "ml_level": "중",
        "domain_1": "물류 / 커머스",
        "domain_2": "제조 / 스마트팩토리",
        "teacher": ("중", "중"),
    },
    {
        "name": "가상학생06",
        "email": "dummy06@test.com",
        "major_name": "데이터사이언스학과",
        "job_title": "Data Scientist",
        "career_keywords": "Python, Machine Learning, Pandas, Scikit-learn",
        "python_level": "상",
        "ml_level": "상",
        "domain_1": "금융 / FinTech",
        "domain_2": "교육 / EdTech",
        "teacher": ("상", "상"),
    },
    {
        "name": "가상학생07",
        "email": "dummy07@test.com",
        "major_name": "전자공학과",
        "job_title": "QA Engineer",
        "career_keywords": "소프트웨어 테스트, 품질관리, 자동화 테스트",
        "python_level": "중",
        "ml_level": "하",
        "domain_1": "제조 / 스마트팩토리",
        "domain_2": "개발 / DevOps",
        "teacher": ("중", "중"),
    },
    {
        "name": "가상학생08",
        "email": "dummy08@test.com",
        "major_name": "국어국문학과",
        "job_title": "콘텐츠 기획자",
        "career_keywords": "콘텐츠 기획, 문서 작성, 사용자 인터뷰",
        "python_level": "하",
        "ml_level": "하",
        "domain_1": "콘텐츠 / 미디어",
        "domain_2": "교육 / EdTech",
        "teacher": None,
    },
    {
        "name": "가상학생09",
        "email": "dummy09@test.com",
        "major_name": "정보통신공학과",
        "job_title": "Cloud Engineer",
        "career_keywords": "Cloud, Linux, Docker, Kubernetes, API, Python",
        "python_level": "중",
        "ml_level": "중",
        "domain_1": "개발 / DevOps",
        "domain_2": "기업업무 / ERP",
        "teacher": ("상", "중"),
    },
    {
        "name": "가상학생10",
        "email": "dummy10@test.com",
        "major_name": "시각디자인학과",
        "job_title": "UX 기획자, 쇼핑몰 운영",
        "career_keywords": "UX, 사용자 조사, 커머스, 서비스 기획",
        "python_level": "하",
        "ml_level": "하",
        "domain_1": "물류 / 커머스",
        "domain_2": "콘텐츠 / 미디어",
        "teacher": None,
    },
]


PREFERENCES = {
    "dummy01@test.com": "dummy04@test.com",
    "dummy04@test.com": "dummy01@test.com",

    "dummy02@test.com": "dummy07@test.com",
    "dummy07@test.com": "dummy02@test.com",

    "dummy03@test.com": "dummy06@test.com",
    "dummy06@test.com": "dummy03@test.com",

    "dummy05@test.com": "dummy02@test.com",
    "dummy08@test.com": None,
    "dummy09@test.com": "dummy01@test.com",
    "dummy10@test.com": "dummy05@test.com",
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


def seed_demo_if_empty():
    if get_student_count() > 0:
        return

    for data in STUDENTS:
        save_student(
            name=data["name"],
            email=data["email"],
            pin="123456",
            major_name=data["major_name"],
            job_title=data["job_title"],
            career_keywords=data["career_keywords"],
            python_level=data["python_level"],
            ml_level=data["ml_level"],
            domain_1=data["domain_1"],
            domain_2=data["domain_2"],
        )

    for data in STUDENTS:
        teacher = data["teacher"]

        if teacher is None:
            continue

        student = get_student_by_email(
            data["email"]
        )

        save_teacher_evaluation(
            student_id=student["id"],
            python_teacher=teacher[0],
            ml_teacher=teacher[1],
        )

    for student_email, preferred_email in PREFERENCES.items():
        student = get_student_by_email(
            student_email
        )

        if preferred_email is None:
            save_preference(
                student["id"],
                None,
            )
            continue

        preferred = get_student_by_email(
            preferred_email
        )

        save_preference(
            student["id"],
            preferred["id"],
        )