import sqlite3
import os
from strands import tool


@tool
def list_appointments() -> str:
    """
    List all available appointments from the database with nice formatting.

    Returns:
        str: Formatted list of all appointments 
    """
    # 데이터베이스가 존재하는지 확인
    if not os.path.exists('appointments.db'):
        return "📅 No appointments found\n\nYour calendar is empty! Time to schedule something exciting! ✨"

    conn = sqlite3.connect('appointments.db')
    conn.row_factory = sqlite3.Row  # 이름으로 컬럼 접근을 가능하게 함
    cursor = conn.cursor()

    # appointments 테이블이 존재하는지 확인
    try:
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='appointments'")
        if not cursor.fetchone():
            conn.close()
            return "📅 No appointments found\n\nYour calendar is empty! Time to schedule something exciting! ✨"

        cursor.execute("SELECT * FROM appointments ORDER BY date")
        rows = cursor.fetchall()

        if not rows:
            conn.close()
            return "📅 No appointments found\n\nYour calendar is empty! Time to schedule something exciting! ✨"

        # 약속 목록 형식 지정
        appointment_lines = [
            "📋 All Your Appointments:",
            "=======================================",
            ""
        ]

        for i, row in enumerate(rows, 1):
            # 날짜와 시간 부분 추출
            date_part = row['date'].split(" ")[0] if " " in row['date'] else row['date']
            time_part = row['date'].split(" ")[1] if " " in row['date'] else "No time specified"

            appointment_lines.extend([
                f"{i}. 📝 {row['title']}",
                f"   📅 Date: {date_part}",
                f"   🕐 Time: {time_part}",
                f"   📍 Location: {row['location']}",
                f"   📄 Description: {row['description']}",
                f"   🆔 ID: {row['id']}",
                ""  # 간격을 위한 빈 줄
            ])

        conn.close()
        return "\n".join(appointment_lines)

    except sqlite3.Error as e:
        conn.close()
        return f"❌ Error retrieving appointments: {str(e)}"