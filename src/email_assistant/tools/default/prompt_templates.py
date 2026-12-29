"""郵件助理使用的工具提示詞。"""

STANDARD_TOOLS_PROMPT = """
1. triage_email(ignore, notify, respond)｜判斷郵件屬於略過、知會或回覆。
2. write_email(to, subject, content)｜將郵件寄給指定收件人。
3. schedule_meeting(attendees, subject, duration_minutes, preferred_day, start_time)｜安排行事曆會議。preferred_day 使用 datetime 物件。
4. check_calendar_availability(day)｜查詢指定日期的可用時段。
5. Done｜郵件已寄出，工作完成。
"""

HITL_TOOLS_PROMPT = """
1. write_email(to, subject, content)｜將郵件寄給指定收件人。
2. schedule_meeting(attendees, subject, duration_minutes, preferred_day, start_time)｜安排行事曆會議。preferred_day 使用 datetime 物件。
3. check_calendar_availability(day)｜查詢指定日期的可用時段。
4. Question(content)｜向使用者提出需要釐清的問題。
5. Done｜郵件已寄出，工作完成。
"""

# 可以在記憶版另外加入記憶專用工具。
HITL_MEMORY_TOOLS_PROMPT = HITL_TOOLS_PROMPT

AGENT_TOOLS_PROMPT = """
1. write_email(to, subject, content)｜將郵件寄給指定收件人。
2. schedule_meeting(attendees, subject, duration_minutes, preferred_day, start_time)｜安排行事曆會議。preferred_day 使用 datetime 物件。
3. check_calendar_availability(day)｜查詢指定日期的可用時段。
4. Done｜郵件已寄出，工作完成。
"""
