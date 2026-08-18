from config import DEMO_MODE
from demo_seed import seed_demo_if_empty
import streamlit as st

from admin.admin_page import render_admin
from config import (
    ADMIN_ID,
    ADMIN_PASSWORD,
    CLASS_SIZE,
)
from db import (
    create_tables,
    get_student,
    get_student_count,
    login_student,
)
from student.dashboard import (
    render_dashboard,
)
from student.mypage import (
    render_mypage,
)
from student.preference import (
    render_preference,
)
from student.register import (
    render_register,
)

st.set_page_config(
    page_title="Team Matching",
    page_icon="👥",
    layout="wide",
)

create_tables()

if DEMO_MODE:
    seed_demo_if_empty()

if "auth_type" not in st.session_state:
    st.session_state.auth_type = None

if "student_id" not in st.session_state:
    st.session_state.student_id = None

if "page" not in st.session_state:
    st.session_state.page = "login"

st.title("Team Matching")

st.caption(
    "LLM 엔지니어 과정 프로젝트 "
    "조편성 시스템"
)

st.divider()

# =========================================================
# 학생 로그인 상태
# =========================================================
if st.session_state.auth_type == "student":
    student = get_student(
        st.session_state.student_id
    )

    if student is None:
        st.session_state.auth_type = None
        st.session_state.student_id = None
        st.rerun()

    col1, col2 = st.columns([5, 1])

    with col1:
        st.caption(
            f"Student "
            f"#{student['anonymous_number']}"
        )

    with col2:
        if st.button(
            "로그아웃",
            use_container_width=True,
        ):
            st.session_state.auth_type = None
            st.session_state.student_id = None
            st.session_state.page = "login"
            st.rerun()

    student_count = (
        get_student_count()
    )

    st.write(
        f"프로필 등록 현황: "
        f"**{student_count} / "
        f"{CLASS_SIZE}명**"
    )

    st.progress(
        min(
            student_count / CLASS_SIZE,
            1.0,
        )
    )

    st.divider()

    menu = st.radio(
        "메뉴",
        [
            "마이페이지",
            "학생 대시보드",
            "선호학생 선택",
        ],
        horizontal=True,
        label_visibility="collapsed",
    )

    st.divider()

    if menu == "마이페이지":
        render_mypage(student)

    elif menu == "학생 대시보드":
        render_dashboard(student)

    elif menu == "선호학생 선택":
        render_preference(student)

# =========================================================
# Admin 로그인 상태
# =========================================================
elif st.session_state.auth_type == "admin":
    col1, col2 = st.columns([5, 1])

    with col1:
        st.caption("Administrator")

    with col2:
        if st.button(
            "Admin 로그아웃",
            use_container_width=True,
        ):
            st.session_state.auth_type = None
            st.session_state.page = "login"
            st.rerun()

    render_admin()

# =========================================================
# 로그인하지 않은 상태
# =========================================================
else:
    if st.session_state.page == "register":
        render_register()

    else:
        tab_student, tab_admin = st.tabs(
            [
                "학생 로그인",
                "Admin",
            ]
        )

        with tab_student:
            st.subheader(
                "학생 로그인"
            )

            with st.form(
                "student_login_form"
            ):
                email = st.text_input(
                    "이메일"
                )

                pin = st.text_input(
                    "PIN",
                    type="password",
                    max_chars=6,
                )

                login_button = (
                    st.form_submit_button(
                        "로그인",
                        use_container_width=True,
                    )
                )

            if login_button:
                student = login_student(
                    email.strip().lower(),
                    pin,
                )

                if student is None:
                    st.error(
                        "이메일 또는 PIN이 "
                        "올바르지 않습니다."
                    )

                else:
                    st.session_state.auth_type = (
                        "student"
                    )

                    st.session_state.student_id = (
                        student["id"]
                    )

                    st.rerun()

            student_count = (
                get_student_count()
            )

            st.write(
                f"현재 프로필 등록 현황: "
                f"**{student_count} / "
                f"{CLASS_SIZE}명**"
            )

            st.progress(
                min(
                    student_count / CLASS_SIZE,
                    1.0,
                )
            )

            if student_count < CLASS_SIZE:
                if st.button(
                    "신규 프로필 등록",
                    use_container_width=True,
                ):
                    st.session_state.page = (
                        "register"
                    )

                    st.rerun()

            else:
                st.success(
                    "프로필 등록이 마감되었습니다."
                )

        with tab_admin:
            st.subheader(
                "Admin 로그인"
            )

            with st.form(
                "admin_login_form"
            ):
                admin_id = st.text_input(
                    "Admin ID"
                )

                admin_password = (
                    st.text_input(
                        "Password",
                        type="password",
                    )
                )

                admin_login = (
                    st.form_submit_button(
                        "Admin 로그인",
                        use_container_width=True,
                    )
                )

            if admin_login:
                if (
                    admin_id == ADMIN_ID
                    and
                    admin_password
                    == ADMIN_PASSWORD
                ):
                    st.session_state.auth_type = (
                        "admin"
                    )

                    st.rerun()

                else:
                    st.error(
                        "Admin ID 또는 "
                        "Password가 올바르지 않습니다."
                    )