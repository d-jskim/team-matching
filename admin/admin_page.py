import streamlit as st

from admin.preference_status import (
    render_preference_status,
)
from admin.student_management import (
    render_student_management,
)
from admin.teacher_evaluation import (
    render_teacher_evaluation,
)
from admin.team_matching import (
    render_team_matching,
)

def render_admin():
    st.subheader("Admin")

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "학생 관리",
            "교사 평가",
            "선호 현황",
            "조편성",
        ]
    )

    with tab1:
        render_student_management()

    with tab2:
        render_teacher_evaluation()

    with tab3:
        render_preference_status()

    with tab4:
        render_team_matching()