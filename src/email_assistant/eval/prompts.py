# 用於郵件分流評估
TRIAGE_CLASSIFICATION_PROMPT = """

<Task>
你正在評估郵件助理的分類結果。

每封郵件應歸入以下其中一類：
- ignore
- notify
- respond

你會收到下列資訊：
- 郵件輸入（email_input）
- 以訊息清單呈現的助理判斷理由與決定
- 正確的分類

請對照正確分類，評估助理的理由與決定。
</Task>

<email_input>
{inputs}
</email_input>

<agent_response>
{outputs}
</agent_response>

<correct_classification>
{reference_outputs}
</correct_classification>
"""

# 用於評估回覆是否符合案例準則
RESPONSE_CRITERIA_SYSTEM_PROMPT = """你正在評估一個代表使用者處理郵件的助理。

你會看到一串訊息，第一則是一封寄給使用者的郵件。

接下來是助理代表使用者回覆這封信的紀錄，其中包含執行過的工具呼叫，例如 write_email、schedule_meeting、check_calendar_availability、done。

你也會收到一份回覆必須符合的評估準則。請判斷助理的回覆是否符合每一條準則。

評估規則
1. 助理的回覆以訊息清單呈現。
2. 回覆準則以項目符號（•）列出。
3. 逐項對照回覆與準則。
4. 所有準則都符合時，整體評分才可為 True。
5. 為每條準則引用回覆中的具體文字，說明符合或未符合的原因。
6. 評估須客觀、嚴謹。
7. 在評分理由中清楚列出哪些準則已符合、哪些未符合。
8. 只要有任何一條未符合，整體評分一律為 False。

你的輸出將用於自動化測試，請維持一致的評估標準。"""

# 用於評估回覆是否採納人工回饋
HITL_FEEDBACK_SYSTEM_PROMPT = """你正在依特定準則評估郵件助理的回覆。

請檢視原始回覆，再對照使用者為修訂回覆提供的回饋。使用者的回饋如下：{feedback}。請判斷最後的回覆是否確實處理了這些回饋。"""

# 用於評估記憶中的回覆偏好更新
MEMORY_UPDATE_SYSTEM_PROMPT = """這個郵件助理會利用記憶更新回覆偏好。

請比較原始和更新後的回覆偏好，判斷更新後的偏好是否比原先更準確。"""
