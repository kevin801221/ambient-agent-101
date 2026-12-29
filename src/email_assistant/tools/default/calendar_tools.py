from datetime import datetime
from langchain_core.tools import tool

@tool
def schedule_meeting(
    attendees: list[str], subject: str, duration_minutes: int, preferred_day: datetime, start_time: int
) -> str:
    """在行事曆安排會議。"""
    # Placeholder response - in real app would check calendar and schedule
    date_str = preferred_day.strftime("%A, %B %d, %Y")
    return f"已安排會議「{subject}」。日期 {date_str}，開始時間 {start_time}，共 {duration_minutes} 分鐘，參與者 {len(attendees)} 人。"

@tool
def check_calendar_availability(day: str) -> str:
    """查詢指定日期的行事曆可用時段。"""
    # Placeholder response - in real app would check actual calendar
    return f"{day} 的可用時段：上午 9:00、下午 2:00、下午 4:00。"
