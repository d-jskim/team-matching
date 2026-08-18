import streamlit as st

from config import CLASS_SIZE
from db import (
    get_mutual_pairs,
    get_preference_status_rows,
    get_preference_submission_count,
)


def render_preference_status():
    st.subheader("선호 현황")

    submission_count = get_preference_submission_count()

    st.write(
        f"선호학생 제출 현황: "
        f"**{submission_count} / {CLASS_SIZE}명**"
    )

    st.progress(
        min(submission_count / CLASS_SIZE, 1.0)
    )

    st.markdown("### 상호 선택")

    mutual_pairs = get_mutual_pairs()

    if not mutual_pairs:
        st.info("현재 상호 선택된 학생이 없습니다.")
    else:
        for pair in mutual_pairs:
            st.success(
                f"#{pair['student_1_number']} "
                f"{pair['student_1_name']} ↔ "
                f"#{pair['student_2_number']} "
                f"{pair['student_2_name']}"
            )

    st.markdown("### 전체 선택 현황")

    rows = get_preference_status_rows()
    display_rows = []

    for row in rows:
        if not row["submitted"]:
            selected = "미제출"
        elif row["preferred_student_id"] is None:
            selected = "선호 없음"
        else:
            selected = (
                f"#{row['preferred_anonymous_number']}"
            )

        display_rows.append({
            "익명번호": f"#{row['anonymous_number']}",
            "이름": row["name"],
            "선호학생": selected,
            "받은 선택 수": row["received_count"],
        })

    st.dataframe(
        display_rows,
        use_container_width=True,
        hide_index=True,
    )