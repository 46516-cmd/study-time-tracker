
"""Data Layer: อ่านและบันทึกประวัติการเรียนลงไฟล์ JSON"""

import json
from pathlib import Path

# กำหนดตำแหน่งไฟล์ข้อมูลให้อยู่ในโฟลเดอร์เดียวกับ data_store.py
DATA_FILE = Path(__file__).resolve().parent / "study_records.json"


def load_records():
    """
    อ่านข้อมูลประวัติการเรียนจากไฟล์ JSON
    ถ้ายังไม่มีไฟล์ ให้คืนค่าเป็น list ว่าง
    """
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    return records


def save_record(record):
    """
    เพิ่มข้อมูลการเรียนใหม่ลงในไฟล์ JSON
    โดยเก็บข้อมูลเดิมไว้ทั้งหมด
    """
    records = load_records()

    records.append(record)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(
            records,
            file,
            ensure_ascii=False,
            indent=2
        )

    return True
