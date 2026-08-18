import streamlit as st

from config import CLASS_SIZE
from db import (
    get_preference,
    get_student,
    get_student_by_anonymous_number,
    get_student_count,
    save_preference,
)


def render_preference(student):
    st.subheader("선호학생 선택")

    student_count = get_student_count()

    if student_count < CLASS_SIZE:
        remaining = CLASS_SIZE - student_count

        st.info(
            "전체 학생의 프로필 등록이 완료된 후 "
            "선호학생 선택이 시작됩니다."
        )

        st.write(
            f"현재 **{remaining}명**의 등록을 기다리고 있습니다."
        )
        return

    st.write(
        "같은 프로젝트 팀을 가장 희망하는 학생 1명을 선택해주세요."
    )

    st.caption(
        "선택 결과, 받은 선택 수, 상호 선택 여부는 "
        "다른 학생에게 공개되지 않습니다."
    )

    preference = get_preference(student["id"])

    if not preference["submitted"]:
        st.warning(
            "아직 선호학생 선택을 제출하지 않았습니다."
        )

    elif preference["preferred_student_id"] is None:
        st.info(
            "현재 '특별히 선호하는 학생 없음'으로 제출되어 있습니다."
        )

    else:
        selected = get_student(
            preference["preferred_student_id"]
        )

        if selected:
            st.success(
                f"현재 선택: "
                f"Student #{selected['anonymous_number']}"
            )

    with st.form("preference_form"):
        preference_type = st.radio(
            "선택",
            [
                "선호학생 1명 선택",
                "특별히 선호하는 학생 없음",
            ],
        )

        number_text = st.text_input(
            "선호학생 익명번호",
            placeholder="예: 5831",
            disabled=(
                preference_type
                == "특별히 선호하는 학생 없음"
            ),
        )

        submitted = st.form_submit_button(
            "선호학생 제출",
            use_container_width=True,
        )

    if not submitted:
        return

    if preference_type == "특별히 선호하는 학생 없음":
        save_preference(
            student["id"],
            None,
        )

        st.success("저장되었습니다.")
        st.rerun()

    number_text = number_text.strip()

    if not number_text.isdigit():
        st.error(
            "익명번호를 숫자로 입력해주세요."
        )
        return

    preferred = get_student_by_anonymous_number(
        int(number_text)
    )

    if preferred is None:
        st.error(
            "해당 익명번호의 학생이 없습니다."
        )
        return

    if preferred["id"] == student["id"]:
        st.error(
            "자기 자신은 선택할 수 없습니다."
        )
        return

    save_preference(
        student["id"],
        preferred["id"],
    )

    st.success(
        f"Student #{preferred['anonymous_number']}을(를) 선택했습니다."
    )

    st.rerun()