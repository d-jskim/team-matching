import streamlit as st

from config import (
    CLASS_SIZE,
    DOMAINS,
)
from db import (
    get_career_keyword_options,
    get_job_title_options,
    get_public_students,
    get_student_count,
    split_csv_values,
)
from services.classifier import (
    classify_career,
    classify_major,
)

def render_dashboard(student):
    st.subheader("학생 대시보드")

    student_count = get_student_count()

    if student_count < CLASS_SIZE:
        remaining = (
            CLASS_SIZE - student_count
        )

        st.info(
            "전체 학생의 프로필 등록이 "
            "완료된 후 익명 프로필이 공개됩니다."
        )

        st.write(
            f"현재 **{remaining}명**의 "
            f"등록을 기다리고 있습니다."
        )

        return

    public_students = (
        get_public_students(
            student["id"]
        )
    )

    st.markdown("### 프로필 필터")

    col1, col2, col3 = st.columns(3)

    with col1:
        selected_domains = st.multiselect(
            "관심 분야",
            DOMAINS,
        )

    with col2:
        selected_jobs = st.multiselect(
            "이전 직무",
            get_job_title_options(),
        )

    with col3:
        selected_keywords = st.multiselect(
            "경력 키워드",
            get_career_keyword_options(),
        )

    st.caption(
        "※ 같은 필터에서 여러 항목을 "
        "선택하면 하나라도 일치하는 학생을 "
        "표시합니다. (OR 조건)"
    )

    st.caption(
        "※ 서로 다른 필터 종류는 "
        "동시에 만족해야 합니다. "
        "(AND 조건)"
    )

    filtered_students = []

    for other in public_students:
        if selected_domains:
            domains = [
                other["domain_1"],
                other["domain_2"],
            ]

            if not any(
                domain in selected_domains
                for domain in domains
                if domain
            ):
                continue

        if selected_jobs:
            student_jobs = {
                item.casefold()
                for item in split_csv_values(
                    other["job_title"]
                )
            }

            filter_jobs = {
                item.casefold()
                for item in selected_jobs
            }

            if not (
                student_jobs & filter_jobs
            ):
                continue

        if selected_keywords:
            student_keywords = {
                item.casefold()
                for item in split_csv_values(
                    other["career_keywords"]
                )
            }

            filter_keywords = {
                item.casefold()
                for item in selected_keywords
            }

            if not (
                student_keywords
                & filter_keywords
            ):
                continue

        filtered_students.append(other)

    st.write(
        f"조건에 맞는 학생: "
        f"**{len(filtered_students)}명**"
    )

    if not filtered_students:
        st.info(
            "선택한 조건에 해당하는 "
            "학생이 없습니다."
        )
        return

    columns = st.columns(2)

    for index, other in enumerate(
        filtered_students
    ):
        major_result = classify_major(
            other["major_name"]
        )

        career_result = classify_career(
            other["job_title"],
            other["career_keywords"],
        )

        jobs = split_csv_values(
            other["job_title"]
        )

        keywords = split_csv_values(
            other["career_keywords"]
        )

        with columns[index % 2]:
            with st.container(
                border=True
            ):
                st.markdown(
                    f"### Student "
                    f"#{other['anonymous_number']}"
                )

                st.write(
                    f"**전공 구분:** "
                    f"{major_result}"
                )

                st.write(
                    f"**유관경력:** "
                    f"{career_result}"
                )

                st.write(
                    f"**Python:** "
                    f"{other['python_level']}"
                )

                st.write(
                    f"**ML/DL:** "
                    f"{other['ml_level']}"
                )

                st.write(
                    f"**관심 1순위:** "
                    f"{other['domain_1']}"
                )

                if other["domain_2"]:
                    st.write(
                        f"**관심 2순위:** "
                        f"{other['domain_2']}"
                    )

                if jobs:
                    st.write(
                        "**이전 직무:** "
                        + " · ".join(jobs)
                    )

                if keywords:
                    st.write(
                        "**경력 키워드:** "
                        + " · ".join(keywords)
                    )