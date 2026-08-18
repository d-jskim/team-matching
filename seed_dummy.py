from db import (
    create_tables,
    email_exists,
    get_student_count,
    save_student
)


create_tables()


dummy_students = [
    {
        "name": "가상학생01",
        "email": "dummy01@test.com",
        "pin": "123456",
        "major_name": "컴퓨터공학과",
        "job_title": "Backend Developer",
        "career_keywords": "Python, FastAPI, REST API, SQL, Docker",
        "python_level": "상",
        "ml_level": "중",
        "domain_1": "개발 / DevOps",
        "domain_2": "기업업무 / ERP",
    },
    {
        "name": "가상학생02",
        "email": "dummy02@test.com",
        "pin": "123456",
        "major_name": "기계공학과",
        "job_title": "생산기술 엔지니어",
        "career_keywords": "공정 개선, 설비 관리, 생산 데이터 분석",
        "python_level": "중",
        "ml_level": "하",
        "domain_1": "제조 / 스마트팩토리",
        "domain_2": "물류 / 커머스",
    },
    {
        "name": "가상학생03",
        "email": "dummy03@test.com",
        "pin": "123456",
        "major_name": "경영학과",
        "job_title": "서비스 기획자",
        "career_keywords": "서비스 기획, 고객 분석, 요구사항 정의",
        "python_level": "하",
        "ml_level": "하",
        "domain_1": "금융 / FinTech",
        "domain_2": "기업업무 / ERP",
    },
    {
        "name": "가상학생04",
        "email": "dummy04@test.com",
        "pin": "123456",
        "major_name": "소프트웨어공학과",
        "job_title": "Software Engineer",
        "career_keywords": "Python, Backend, API, Git, Docker, Cloud",
        "python_level": "상",
        "ml_level": "중",
        "domain_1": "개발 / DevOps",
        "domain_2": "콘텐츠 / 미디어",
    },
    {
        "name": "가상학생05",
        "email": "dummy05@test.com",
        "pin": "123456",
        "major_name": "산업공학과",
        "job_title": "Data Engineer",
        "career_keywords": "SQL, ETL, Data Pipeline, Airflow, Database",
        "python_level": "중",
        "ml_level": "중",
        "domain_1": "물류 / 커머스",
        "domain_2": "제조 / 스마트팩토리",
    },
    {
        "name": "가상학생06",
        "email": "dummy06@test.com",
        "pin": "123456",
        "major_name": "데이터사이언스학과",
        "job_title": "Data Scientist",
        "career_keywords": "Python, Machine Learning, Pandas, Scikit-learn, 통계",
        "python_level": "상",
        "ml_level": "상",
        "domain_1": "금융 / FinTech",
        "domain_2": "교육 / EdTech",
    },
    {
        "name": "가상학생07",
        "email": "dummy07@test.com",
        "pin": "123456",
        "major_name": "전자공학과",
        "job_title": "QA Engineer",
        "career_keywords": "소프트웨어 테스트, 품질관리, 자동화 테스트",
        "python_level": "중",
        "ml_level": "하",
        "domain_1": "제조 / 스마트팩토리",
        "domain_2": "개발 / DevOps",
    },
    {
        "name": "가상학생08",
        "email": "dummy08@test.com",
        "pin": "123456",
        "major_name": "국어국문학과",
        "job_title": "콘텐츠 기획자",
        "career_keywords": "콘텐츠 기획, 문서 작성, 사용자 인터뷰",
        "python_level": "하",
        "ml_level": "하",
        "domain_1": "콘텐츠 / 미디어",
        "domain_2": "교육 / EdTech",
    },
    {
        "name": "가상학생09",
        "email": "dummy09@test.com",
        "pin": "123456",
        "major_name": "정보통신공학과",
        "job_title": "Cloud Engineer",
        "career_keywords": "Cloud, Linux, Docker, Kubernetes, API, Python",
        "python_level": "중",
        "ml_level": "중",
        "domain_1": "개발 / DevOps",
        "domain_2": "기업업무 / ERP",
    },
]


for student in dummy_students:

    # 총원 10명 도달 시 중단
    if get_student_count() >= 10:
        break

    # 이미 삽입된 테스트 계정이면 건너뜀
    if email_exists(student["email"]):
        continue

    anonymous_number = save_student(
        name=student["name"],
        email=student["email"],
        pin=student["pin"],
        major_name=student["major_name"],
        job_title=student["job_title"],
        career_keywords=student["career_keywords"],
        python_level=student["python_level"],
        ml_level=student["ml_level"],
        domain_1=student["domain_1"],
        domain_2=student["domain_2"],
    )

    print(
        f"{student['name']} 등록 완료 "
        f"→ Student #{anonymous_number}"
    )


print()
print(
    f"현재 프로필 등록 인원: "
    f"{get_student_count()} / 10명"
)