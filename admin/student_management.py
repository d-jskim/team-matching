import streamlit as st

from db import get_all_students_with_teacher_evaluation
from services.classifier import (
    classify_career,
    classify_major,
)


def render_student_management():
    st.subheader("학생 관리")

    students = get_all_students_with_teacher_evaluation()

    if not students:
        st.info("등록된 학생이 없습니다.")
        return

    st.write(f"전체 학생: **{len(students)}명**")

    rows = []

    for student in students:
        rows.append({
            "익명번호": f"#{student['anonymous_number']}",
            "이름": student["name"],
            "이메일": student["email"],
            "학과": student["major_name"],
            "전공구분": classify_major(
                student["major_name"]
            ),
            "이전직무": student["job_title"] or "",
            "유관경력": classify_career(
                student["job_title"],
                student["career_keywords"],
            ),
            "경력키워드": student["career_keywords"] or "",
            "Python 자기평가": student["python_level"],
            "Python 교사평가": (
                student["python_teacher"]
                if student["python_teacher"] is not None
                else "미평가"
            ),
            "ML/DL 자기평가": student["ml_level"],
            "ML/DL 교사평가": (
                student["ml_teacher"]
                if student["ml_teacher"] is not None
                else "미평가"
            ),
            "관심 1순위": student["domain_1"],
            "관심 2순위": student["domain_2"] or "",
        })

    st.dataframe(
        rows,
        use_container_width=True,
        hide_index=True,
    )