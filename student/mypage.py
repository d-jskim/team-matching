import streamlit as st

from config import (
    DOMAINS,
    ML_LEVELS,
    PYTHON_LEVELS,
)
from db import update_student
from services.classifier import (
    normalize_csv_text,
)

def render_mypage(student):
    st.subheader("마이페이지")

    st.info(
        f"내 익명번호: "
        f"Student #{student['anonymous_number']}"
    )

    domain_2_options = (
        ["선택하지 않음"] + DOMAINS
    )

    if student["domain_2"]:
        domain_2_index = (
            domain_2_options.index(
                student["domain_2"]
            )
        )
    else:
        domain_2_index = 0

    with st.form("update_profile_form"):
        name = st.text_input(
            "이름",
            value=student["name"],
        )

        st.text_input(
            "이메일",
            value=student["email"],
            disabled=True,
        )

        major_name = st.text_input(
            "학과명",
            value=student["major_name"],
        )

        job_title = st.text_input(
            "이전 직무",
            value=student["job_title"] or "",
        )

        career_keywords = st.text_area(
            "경력 키워드",
            value=(
                student["career_keywords"]
                or ""
            ),
        )

        python_level = st.radio(
            "Python 숙련도",
            PYTHON_LEVELS,
            horizontal=True,
            index=PYTHON_LEVELS.index(
                student["python_level"]
            ),
        )

        ml_level = st.radio(
            "ML/DL 이해도",
            ML_LEVELS,
            horizontal=True,
            index=ML_LEVELS.index(
                student["ml_level"]
            ),
        )

        domain_1 = st.selectbox(
            "1순위 관심 도메인",
            DOMAINS,
            index=DOMAINS.index(
                student["domain_1"]
            ),
        )

        domain_2 = st.selectbox(
            "2순위 관심 도메인",
            domain_2_options,
            index=domain_2_index,
        )

        submitted = (
            st.form_submit_button(
                "수정 저장",
                use_container_width=True,
            )
        )

    if not submitted:
        return

    if not name.strip():
        st.error(
            "이름을 입력해주세요."
        )
        return

    if not major_name.strip():
        st.error(
            "학과명을 입력해주세요."
        )
        return

    if (
        domain_2 != "선택하지 않음"
        and domain_1 == domain_2
    ):
        st.error(
            "관심 도메인 1순위와 "
            "2순위는 달라야 합니다."
        )
        return

    if domain_2 == "선택하지 않음":
        domain_2 = None

    update_student(
        student_id=student["id"],
        name=name.strip(),
        major_name=major_name.strip(),
        job_title=normalize_csv_text(
            job_title
        ),
        career_keywords=normalize_csv_text(
            career_keywords
        ),
        python_level=python_level,
        ml_level=ml_level,
        domain_1=domain_1,
        domain_2=domain_2,
    )

    st.success(
        "프로필이 수정되었습니다."
    )

    st.rerun()