import streamlit as st

from config import (
    ML_LEVELS,
    PYTHON_LEVELS,
)
from db import (
    get_all_students,
    get_teacher_evaluation,
    save_teacher_evaluation,
)


def render_teacher_evaluation():
    st.subheader("교사 평가")
    st.caption(
        "교사 평가는 Admin만 볼 수 있으며 학생 화면에는 공개되지 않습니다."
    )

    students = get_all_students()

    if not students:
        st.info("등록된 학생이 없습니다.")
        return

    student_map = {
        f"#{student['anonymous_number']} {student['name']}": student
        for student in students
    }

    selected_label = st.selectbox(
        "학생 선택",
        list(student_map.keys()),
    )

    student = student_map[selected_label]

    st.write(
        f"학생 자기평가 — "
        f"Python: **{student['python_level']}** / "
        f"ML/DL: **{student['ml_level']}**"
    )

    evaluation = get_teacher_evaluation(
        student["id"]
    )

    python_index = None
    ml_index = None

    if evaluation:
        if evaluation["python_teacher"] in PYTHON_LEVELS:
            python_index = PYTHON_LEVELS.index(
                evaluation["python_teacher"]
            )

        if evaluation["ml_teacher"] in ML_LEVELS:
            ml_index = ML_LEVELS.index(
                evaluation["ml_teacher"]
            )

    with st.form(
        f"teacher_evaluation_form_{student['id']}"
    ):
        python_teacher = st.radio(
            "Python 교사 평가",
            PYTHON_LEVELS,
            horizontal=True,
            index=python_index,
        )

        ml_teacher = st.radio(
            "ML/DL 교사 평가",
            ML_LEVELS,
            horizontal=True,
            index=ml_index,
        )

        submitted = st.form_submit_button(
            "교사 평가 저장",
            use_container_width=True,
        )

    if submitted:
        if python_teacher is None:
            st.error("Python 교사 평가를 선택해주세요.")
            return

        if ml_teacher is None:
            st.error("ML/DL 교사 평가를 선택해주세요.")
            return

        save_teacher_evaluation(
            student_id=student["id"],
            python_teacher=python_teacher,
            ml_teacher=ml_teacher,
        )
        
        st.success("교사 평가가 저장되었습니다.")
        st.rerun()