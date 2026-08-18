import os

CLASS_SIZE = 10

DOMAINS = [
    "제조 / 스마트팩토리",
    "물류 / 커머스",
    "금융 / FinTech",
    "교육 / EdTech",
    "기업업무 / ERP",
    "법률 / 공공",
    "개발 / DevOps",
    "콘텐츠 / 미디어",
]

PYTHON_LEVELS = ["상", "중", "하"]
ML_LEVELS = ["상", "중", "하"]

# MVP용 Admin 계정
# 배포 전에는 Streamlit Secrets 또는 환경변수로 변경
ADMIN_ID = os.getenv("TEAM_MATCHING_ADMIN_ID", "admin")
ADMIN_PASSWORD = os.getenv("TEAM_MATCHING_ADMIN_PASSWORD", "admin1234")

"""
ID: admin
Password: admin1234
"""
