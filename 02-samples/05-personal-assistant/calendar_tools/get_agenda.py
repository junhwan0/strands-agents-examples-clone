import sqlite3
from datetime import datetime
from strands import tool

@tool
def get_agenda(date: str) -> str:
    """
    Retrieve the agenda for a specific day, showing all appointments scheduled for that date.

    Args:
        date (str): Date to get agenda for (format: YYYY-MM-DD).

    Returns:
        str: Formatted agenda for the specified date with all appointments.

    Raises:
        ValueError: If the date format is invalid.
    """
    # 날짜 형식 검증
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in format 'YYYY-MM-DD'")

    conn = sqlite3.connect("appointments.db")
    cursor = conn.cursor()

    # appointments 테이블이 존재하지 않으면 생성
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS appointments (
        id TEXT PRIMARY KEY,
        date TEXT,
        location TEXT,
        title TEXT,
        description TEXT
    )
    """
    )

    # 특정 날짜의 약속 조회 (LIKE를 사용하여 날짜 부분 매칭)
    cursor.execute(
        "SELECT id, date, location, title, description FROM appointments WHERE date LIKE ? ORDER BY date",
        (f"{date}%",)
    )

    appointments = cursor.fetchall()
    conn.close()

    if not appointments:
        return f"No appointments scheduled for {date}"

    # 일정 형식 지정
    agenda_lines = [f"📅 Agenda for {date}:", "=" * 30]

    for appointment in appointments:
        appointment_id, appointment_date, location, title, description = appointment
        # datetime 문자열에서 시간 추출
        time_part = appointment_date.split(" ")[1] if " " in appointment_date else "No time specified"

        agenda_lines.append(f"🕐 {time_part} - {title}")
        agenda_lines.append(f"   📍 Location: {location}")
        agenda_lines.append(f"   📝 Description: {description}")
        agenda_lines.append(f"   🆔 ID: {appointment_id}")
        agenda_lines.append("")  # 간격을 위한 빈 줄

    return "\n".join(agenda_lines)