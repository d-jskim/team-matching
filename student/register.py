import streamlit as st

from config import (
    CLASS_SIZE,
    DOMAINS,
    ML_LEVELS,
    PYTHON_LEVELS,
)
from db import (
    email_exists,
    get_student_count,
    save_student,
)
from services.classifier import (
    normalize_csv_text,
)

def render_register():
    student_count = get_student_count()

    if student_count >= CLASS_SIZE:
        st.warning(
            "프로필 등록이 마감되었습니다."
        )

        if st.button(
            "로그인 화면으로 이동",
            use_container_width=True,
        ):
            st.session_state.page = "login"
            st.rerun()

        return

    col1, col2 = st.columns([4, 1])

    with col1:
        st.subheader(
            "신규 프로필 등록"
        )

    with col2:
        if st.button(
            "로그인으로",
            use_container_width=True,
        ):
            st.session_state.page = "login"
            st.rerun()

    st.write(
        f"현재 등록 현황: "
        f"**{student_count} / {CLASS_SIZE}명**"
    )

    st.progress(
        student_count / CLASS_SIZE
    )

    st.caption(
        "이전 직무와 경력 키워드는 "
        "여러 개일 경우 쉼표(,)로 구분해주세요."
    )

    with st.form("register_form"):
        st.markdown("### 기본 정보")

        name = st.text_input("이름")

        email = st.text_input(
            "이메일",
            placeholder="student@example.com",
        )

        pin = st.text_input(
            "PIN",
            type="password",
            max_chars=6,
            placeholder="숫자 6자리",
        )

        pin_confirm = st.text_input(
            "PIN 확인",
            type="password",
            max_chars=6,
        )

        major_name = st.text_input(
            "학과명",
            placeholder="예: 기계공학과",
        )

        st.divider()
        st.markdown("### 경력")

        job_title = st.text_input(
            "이전 직무",
            placeholder=(
                "예: Data Architect, PM"
            ),
        )

        career_keywords = st.text_area(
            "경력 키워드",
            placeholder=(
                "예: Python, SQL, "
                "Data Governance, ERP"
            ),
        )

        st.divider()
        st.markdown("### 기술 역량")

        python_level = st.radio(
            "Python 숙련도",
            PYTHON_LEVELS,
            horizontal=True,
            index=None,
        )

        st.caption(
            "상: 독립적인 프로그램 구현 가능 / "
            "중: 데이터 처리·ML 코드 작성 가능 / "
            "하: 기본 문법 및 예제 수정 가능"
        )

        ml_level = st.radio(
            "머신러닝 / 딥러닝 이해도",
            ML_LEVELS,
            horizontal=True,
            index=None,
        )

        st.caption(
            "상: 모델 학습·평가·실험 설계 가능 / "
            "중: 전처리·학습·평가지표 활용 가능 / "
            "하: 기본 ML/DL 개념 이해"
        )

        st.divider()
        st.markdown("### 관심 도메인")

        domain_1 = st.selectbox(
            "1순위 관심 도메인",
            ["선택하세요"] + DOMAINS,
        )

        domain_2 = st.selectbox(
            "2순위 관심 도메인",
            ["선택하지 않음"] + DOMAINS,
        )

        submitted = (
            st.form_submit_button(
                "프로필 등록",
                use_container_width=True,
            )
        )

    if not submitted:
        return

    email = email.strip().lower()

    if not name.strip():
        st.error("이름을 입력해주세요.")
        return

    if not email:
        st.error("이메일을 입력해주세요.")
        return

    if "@" not in email or "." not in email:
        st.error(
            "올바른 이메일 형식을 입력해주세요."
        )
        return

    if email_exists(email):
        st.error(
            "이미 등록된 이메일입니다."
        )
        return

    if not pin.isdigit() or len(pin) != 6:
        st.error(
            "PIN은 숫자 6자리로 입력해주세요."
        )
        return

    if pin != pin_confirm:
        st.error(
            "PIN이 서로 일치하지 않습니다."
        )
        return

    if not major_name.strip():
        st.error(
            "학과명을 입력해주세요."
        )
        return

    if python_level is None:
        st.error(
            "Python 숙련도를 선택해주세요."
        )
        return

    if ml_level is None:
        st.error(
            "머신러닝 / 딥러닝 이해도를 "
            "선택해주세요."
        )
        return

    if domain_1 == "선택하세요":
        st.error(
            "1순위 관심 도메인을 선택해주세요."
        )
        return

    if (
        domain_2 != "선택하지 않음"
        and domain_1 == domain_2
    ):
        st.error(
            "1순위와 2순위 관심 도메인은 "
            "다르게 선택해주세요."
        )
        return

    if domain_2 == "선택하지 않음":
        domain_2 = None

    anonymous_number = save_student(
        name=name.strip(),
        email=email,
        pin=pin,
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
        "프로필 등록이 완료되었습니다."
    )

    st.info(
        f"내 익명번호는 "
        f"Student #{anonymous_number} 입니다."
    )

    st.caption(
        "익명번호를 기억하지 않아도 됩니다. "
        "이메일과 PIN으로 로그인하면 "
        "마이페이지에서 다시 확인할 수 있습니다."
    )