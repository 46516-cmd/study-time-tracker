"""Logic Layer: ตรวจสอบข้อมูลและจำแนกระยะเวลาเรียน (ไม่ยุ่งกับหน้าเว็บหรือไฟล์)"""

MIN_DURATION = 1
MAX_DURATION = 240


def validate_input(subject, duration):
    """คืนข้อความ error ถ้าข้อมูลผิด หรือคืน None ถ้าข้อมูลถูกต้อง"""
    if not isinstance(subject, str) or not subject.strip():
        return "กรุณากรอกชื่อวิชา"
    # bool เป็นชนิดย่อยของ int จึงต้องตัดออกเอง
    if not isinstance(duration, int) or isinstance(duration, bool):
        return "เวลาเรียนต้องเป็นจำนวนเต็ม"
    if duration < MIN_DURATION or duration > MAX_DURATION:
        return f"เวลาเรียนต้องอยู่ระหว่าง {MIN_DURATION}-{MAX_DURATION} นาที"
    return None


def classify_duration(duration):
    """จำแนกระยะเวลาเรียนเป็น Short / Medium / Long"""
    if duration < 30:
        return "Short"
    if duration < 60:
        return "Medium"
    return "Long"
