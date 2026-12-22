
"""UI Layer: หน้าเว็บ Streamlit รับข้อมูลและแสดงผล"""
from datetime import datetime

import streamlit as st

from data_store import load_records, save_record
from logic import classify_duration, validate_input

st.title("📚 Study Time Tracker")

with st.form("study_form", clear_on_submit=False):
    subject = st.text_input("ชื่อวิชา (Subject)")
    duration = st.number_input(
        "เวลาเรียน (นาที)",
        value=30,
        step=1
    )
    submitted = st.form_submit_button("บันทึก")

if submitted:
    error = validate_input(subject, duration)

    if error:
        st.error(error)
    else:
        category = classify_duration(duration)

        save_record({
            "subject": subject.strip(),
            "duration": duration,
            "category": category,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        })
        st.success(
            f"บันทึกแล้ว: {subject.strip()} "
            f"{duration} นาที ({category})"
        )

st.subheader("ประวัติการเรียน")

records = load_records()

if records:
    st.table([
        {
            "วันที่บันทึก": r["created_at"],
            "วิชา": r["subject"],
            "นาที": r["duration"],
            "ประเภท": r["category"],
        }
        for r in records
    ])
else:
    st.info("ยังไม่มีประวัติการเรียน")
