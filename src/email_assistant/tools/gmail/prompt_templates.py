"""Gmail 整合版的工具提示詞。"""

GMAIL_TOOLS_PROMPT = """
1. send_email_tool(email_id, response_text, email_address, additional_recipients)｜回覆原本的 Gmail 郵件對話串。
2. check_calendar_tool(dates)｜查詢指定日期在 Google Calendar 的可用時段。日期格式為 DD-MM-YYYY。
3. schedule_meeting_tool(attendees, title, start_time, end_time, organizer_email, timezone)｜安排會議並寄出邀請。開始與結束時間使用 ISO 格式 YYYY-MM-DDTHH:MM:SS。
4. Question(content)｜向使用者提出需要釐清的問題。
5. Done｜郵件已寄出，工作完成。
"""

COMBINED_TOOLS_PROMPT = """
1. fetch_emails_tool(email_address, minutes_since)｜從 Gmail 取得最近的郵件。
2. send_email_tool(email_id, response_text, email_address, additional_recipients)｜回覆原本的 Gmail 郵件對話串。
3. check_calendar_tool(dates)｜查詢指定日期在 Google Calendar 的可用時段。
4. schedule_meeting_tool(attendees, title, start_time, end_time, organizer_email, timezone)｜安排會議並寄出邀請。
5. write_email(to, subject, content)｜為指定收件人擬寫郵件。
6. triage_email(ignore, notify, respond)｜判斷郵件屬於略過、知會或回覆。
7. check_calendar_availability(day)｜查詢指定日期的可用時段。
8. Done｜郵件已寄出，工作完成。
"""
