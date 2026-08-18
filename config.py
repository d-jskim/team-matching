import os
import streamlit as st


def get_setting(name, default):
    try:
        if name in st.secrets:
            return str(st.secrets[name])
    except Exception:
        pass

    return os.getenv(name, default)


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

ADMIN_ID = get_setting(
    "TEAM_MATCHING_ADMIN_ID",
    "admin",
)

ADMIN_PASSWORD = get_setting(
    "TEAM_MATCHING_ADMIN_PASSWORD",
    "admin1234",
)

DEMO_MODE = (
    get_setting(
        "DEMO_MODE",
        "false",
    ).lower()
    == "true"
)