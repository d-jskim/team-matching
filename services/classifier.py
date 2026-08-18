from db import split_csv_values

# MVP 임시 Rule
# 실제 학생 데이터 수집 후 Master DB 방식으로 확장 예정
IT_MAJOR_KEYWORDS = [
    "컴퓨터",
    "소프트웨어",
    "전산",
    "정보통신",
    "정보보호",
    "인공지능",
    "ai",
    "데이터사이언스",
    "데이터과학",
]

CAREER_KEYWORDS = [
    "python",
    "sql",
    "데이터",
    "data",
    "database",
    "데이터베이스",
    "ai",
    "인공지능",
    "머신러닝",
    "machine learning",
    "딥러닝",
    "deep learning",
    "llm",
    "rag",
    "nlp",
    "pytorch",
    "tensorflow",
    "backend",
    "백엔드",
    "cloud",
    "클라우드",
    "etl",
    "api",
    "data architect",
    "data engineer",
    "data governance",
    "데이터 아키텍트",
    "데이터 엔지니어",
    "데이터 거버넌스",
    "데이터 모델링",
    "metadata",
    "메타데이터",
    "mlops",
]

def normalize_csv_text(text):
    return ", ".join(
        split_csv_values(text)
    )

def classify_major(major_name):
    text = (major_name or "").lower()

    for keyword in IT_MAJOR_KEYWORDS:
        if keyword.lower() in text:
            return "전공"

    return "비전공"

def classify_career(
    job_title,
    career_keywords,
):
    text = (
        f"{job_title or ''} "
        f"{career_keywords or ''}"
    ).lower()

    for keyword in CAREER_KEYWORDS:
        if keyword.lower() in text:
            return "유관경력 있음"

    return "유관경력 없음"