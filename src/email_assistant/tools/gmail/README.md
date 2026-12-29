# 串接 Gmail 與 Google Calendar

這個選修單元把主課程中的模擬工具換成真正的 Gmail 與 Google Calendar API。先完成 OAuth 授權，再用匯入腳本讀取一封測試郵件，交給 `email_assistant_hitl_memory_gmail`。這個圖能寄信、查行事曆、建立活動與修改已讀狀態，請使用測試信箱和行事曆示範。 [Gmail 整合版圖程式碼](../../email_assistant_hitl_memory_gmail.py)

## 取得 Google OAuth 憑證

### 在 Google Cloud 啟用 API 並建立用戶端

1. 在同一個 Google Cloud 專案啟用 Gmail API 和 Google Calendar API。 [Gmail API 啟用步驟](https://developers.google.com/workspace/gmail/api/quickstart/python?hl=zh-tw#enable_the_api) · [Calendar API 啟用步驟](https://developers.google.com/workspace/calendar/api/quickstart/python?hl=zh-tw#enable_the_api)
2. 在 Google Auth platform 設定 OAuth 同意畫面。用一般 Gmail 帳號測試時，在 Audience 選擇 **External**，再把授權帳號加到 **Test users**。 [Google OAuth 同意畫面設定](https://developers.google.com/workspace/guides/configure-oauth-consent?hl=zh-tw)
3. 在 **Clients** 建立 OAuth 2.0 用戶端，應用程式類型選 **Desktop app**。下載用戶端 JSON。 [桌面應用程式授權步驟](https://developers.google.com/workspace/gmail/api/quickstart/python?hl=zh-tw#authorize_credentials_for_a_desktop_application)

<img width="800" alt="Google Auth platform 的 Audience 設定畫面（英文）" src="https://github.com/user-attachments/assets/718da39e-9b10-4a2a-905c-eda87c1c1126" />

### 將用戶端憑證換成授權權杖

完成根目錄的環境設定並啟用虛擬環境。在專案根目錄執行以下指令，將第一個路徑換成剛下載的 JSON。指令先在 `.secrets` 設定本機忽略規則，以免憑證被 Git 納入。 [課前環境設定](../../../../README.md#環境設定)

```bash
mkdir -p src/email_assistant/tools/gmail/.secrets
printf '*\n' > src/email_assistant/tools/gmail/.secrets/.gitignore
mv "/path/to/downloaded/client_secret.json" src/email_assistant/tools/gmail/.secrets/secrets.json
python src/email_assistant/tools/gmail/setup_gmail.py
```

腳本會開啟瀏覽器，要求你登入要用來示範的 Google 帳號並授權。它要求 `gmail.modify` 與 `calendar` 兩個範圍，成功後會在同一個資料夾寫入 `token.json`。接下來的 Gmail API 呼叫使用這份權杖，`secrets.json` 則供 OAuth 設定程式使用。 [OAuth 設定腳本](setup_gmail.py)

## 先在本機匯入一封郵件

### 啟動伺服器與匯入

先寄一封用來示範的未讀測試信到授權信箱。在第一個終端機啟動本機伺服器。

```bash
langgraph dev
```

在第二個終端機啟用同一個虛擬環境，從專案根目錄執行匯入。把 `you@example.com` 換成測試帳號的完整地址。預設使用 `http://127.0.0.1:2024`，`--early` 只處理搜尋結果的第一筆。

```bash
python src/email_assistant/tools/gmail/run_ingest.py \
  --email you@example.com --minutes-since 120 --early
```

匯入腳本會印出 Gmail thread ID、對應的 LangGraph thread ID 與執行建立結果。看到 run 已建立後，到 Studio 或 Agent Inbox 確認分流結果以及是否有待審核的動作。 [匯入腳本](run_ingest.py) · [本機伺服器說明](https://docs.langchain.com/langsmith/local-dev-testing)

### 在 Agent Inbox 完成審核

到 Agent Inbox 新增連線。Deployment URL 填入 `http://127.0.0.1:2024`，Assistant/Graph ID 填入 `email_assistant_hitl_memory_gmail`，Name 填入方便辨識的名稱。開啟待處理項目後，核對收件人與內容，再決定接受、修改、提供回饋或略過。分類為 `notify` 時出現通知卡。分類為 `respond` 時，回覆助理會執行到需要人工審核的工具才暫停。分類為 `ignore` 時會直接結束。 [Agent Inbox](https://dev.agentinbox.ai/) · [整合版圖程式碼](../../email_assistant_hitl_memory_gmail.py)

### 匯入參數

以下預設值與行為以本專案的 `run_ingest.py` 為準。 [匯入腳本](run_ingest.py)

| 參數 | 行為 |
| --- | --- |
| `--email` | 必填。用此地址組合收件人與寄件人搜尋條件。API 實際操作的信箱是 OAuth 授權帳號。 |
| `--minutes-since` | 預設 `120` 分鐘。正數會加上 `after:TIMESTAMP`，`0` 會省略時間條件。 |
| `--include-read` | 省略 `is:unread`，讓搜尋包括已讀郵件。 |
| `--early` | 最多處理搜尋結果中的第一筆。 |
| `--url` | 目標伺服器 URL，預設 `http://127.0.0.1:2024`。 |
| `--graph-name` | 目標圖，預設 `email_assistant_hitl_memory_gmail`。 |
| `--rerun` | 腳本接受此參數。已處理郵件檢查仍是 TODO，開關目前對是否重跑沒有影響。 |
| `--skip-filters` | 腳本接受此參數，目前匯入函式未使用。 |

## 一封 Gmail 郵件如何進入 LangGraph

1. **產生搜尋查詢。** 匯入腳本依序加上寄件人與收件人條件、時間限制與未讀條件。例如 `to:you@example.com OR from:you@example.com after:1745432245 is:unread`。新增 `--include-read` 時，最後一個條件會消失。
2. **取得郵件與正文。** 腳本取出搜尋回傳的 message ID，再逐筆以 `messages.get` 取得該封郵件。它擷取標頭、message ID、thread ID 與正文，優先使用 `text/plain`，其次使用 `text/html`，需要時再找巢狀 MIME 區段。
3. **對應 LangGraph 執行緒。** 腳本用 Gmail thread ID 產生固定的 LangGraph UUID。若執行緒已存在，會嘗試清理之前的 run。接著更新執行緒中繼資料的 `email_id`，再建立新 run。
4. **分類並等待必要的人工作業。** Run 的輸入是 `email_input`，欄位為 `from`、`to`、`subject`、`body`、`id`。圖先分類，再決定是否進入回覆子圖或發出通知。當回覆子圖走到 `Done` 分支時，`mark_as_read_node` 會移除該郵件的 `UNREAD` 標籤。直接略過的路徑可在到達該節點前結束。

目前的匯入腳本只處理 Gmail 搜尋的第一頁，會取回搜尋命中的個別郵件。它沒有抓取完整對話串、篩選最新一封、排除自己寄出的郵件，或跨次去重。由於同一 Gmail 對話串會共用 LangGraph thread ID，重複匯入時，請先查看該 thread 的執行狀態。 [匯入實作](run_ingest.py) · [標為已讀的實作](gmail_tools.py)

### 補充：查詢工具如何讀取完整對話串

`gmail_tools.py` 另外提供 `fetch_group_emails()` 給查詢工具使用。這個函式會逐頁讀取搜尋結果、用 `threads.get` 取得完整對話串，並依 `internalDate` 排序。若最後一封是指定帳號寄出的，就回傳 `user_respond=True` 的標記。其餘情況預設只處理對話串最後一封。函式的 `skip_filters=True` 可放寬搜尋命中必須是最後一封的限制，然後取對話串最後一封來處理。`include_read` 仍獨立控制 Gmail 查詢是否限制未讀。這些選項屬於查詢工具的函式參數，獨立於上面的匯入腳本。 [查詢工具實作](gmail_tools.py)

### 排查沒有收到待審項目

- 終端機顯示沒有符合條件的郵件時，確認 OAuth 授權帳號與 `--email` 的地址，並檢查郵件時間。必要時增加 `--minutes-since`，或加上 `--include-read`。
- 查詢有結果且 run 已建立時，在 Studio 打開該 LangGraph thread，先看 `classification_decision`，再查執行是否停在 `__interrupt__`。待人工審核的流程才會出現在 Agent Inbox。
- 驗證失敗時，確認 `.secrets/token.json` 來自有啟用兩個 API 的同一個 Google Cloud 專案，且其授權帳號在允許的使用者名單中。若設定了 `GMAIL_TOKEN`，匯入腳本會優先嘗試使用環境變數，再查本機檔案。

## 部署到 LangSmith Cloud

1. 先確認本機圖可以啟動與執行。到 LangSmith 的 **Agent Servers** 建立部署，選擇包含這份教材程式碼的 GitHub 儲存庫、分支與根目錄的 `langgraph.json`。 [LangSmith Cloud 部署步驟](https://docs.langchain.com/langsmith/deploy-to-cloud)
2. 在部署的環境變數設定模型金鑰。OpenAI 使用 `OPENAI_API_KEY`。Gemini 使用 `LLM_PROVIDER=gemini` 並設定 `GOOGLE_API_KEY`，也可指定 `GEMINI_MODEL`。另外將 `token.json` 的完整 JSON 設為 `GMAIL_TOKEN`，供匯入函式建立 Gmail 的 OAuth 憑證。 [部署的圖設定](../../../../langgraph.json) · [匯入腳本](run_ingest.py)
3. 部署就緒後取得 API URL。從本機匯入時，Gmail 權杖仍由執行腳本的環境提供。連線至託管的 LangGraph API 時，也請在該終端機設定有權存取部署的 `LANGSMITH_API_KEY`。 [託管 API 測試說明](https://docs.langchain.com/langsmith/deployment-quickstart#5-test-the-api)

```bash
python src/email_assistant/tools/gmail/run_ingest.py \
  --email you@example.com --minutes-since 240 --early \
  --url https://your-deployment.example.com
```

在 Agent Inbox 將 Deployment URL 換成託管 URL，Assistant/Graph ID 保持 `email_assistant_hitl_memory_gmail`，並使用可存取部署的 LangSmith API key。Name 可自行命名。 [Agent Inbox](https://dev.agentinbox.ai/)

## 排程匯入（Cron）

先用上面的指令在託管環境手動驗證一封測試郵件。再透過 `setup_cron.py` 註冊排程。該腳本呼叫 SDK 的 `client.crons.create`，定時啟動部署內的 `cron` 圖。該圖呼叫與手動匯入相同的 `fetch_and_process_emails`，並透過 `--url` 對部署建立郵件處理 run。若此 URL 需要驗證，請讓執行排程的部署環境也能取得授權金鑰。排程以 UTC 解讀。 [Cron 圖](../../cron.py) · [LangSmith 排程說明](https://docs.langchain.com/langsmith/cron-jobs)

```bash
python src/email_assistant/tools/gmail/setup_cron.py \
  --email you@example.com --url https://your-deployment.example.com \
  --schedule '*/10 * * * *' --minutes-since 60
```

| 參數 | 行為 |
| --- | --- |
| `--email`、`--url` | 兩者必填。填入 Gmail 搜尋地址與託管部署 URL。 |
| `--schedule` | 預設 `*/10 * * * *`，每 10 分鐘執行。 |
| `--minutes-since` | 預設 `60` 分鐘，是每次搜尋的回溯窗口。 |
| `--graph-name` | 預設 `email_assistant_hitl_memory_gmail`，是匯入郵件送往的圖。 |
| `--include-read` | 預設僅搜尋未讀信，加入此旗標會納入已讀信。 |

預設每 10 分鐘搜尋最近 60 分鐘，因此多次搜尋範圍會重疊。這個版本尚未實作去重，仍為未讀的信可能再次進入流程。示範時可先在 Studio 核對已存在的 thread 與新 run，再檢查 Agent Inbox。 [排程設定腳本](setup_cron.py)

在已設定 `LANGSMITH_API_KEY` 的 Notebook 中，可用 SDK 列出排程，並依 ID 停止指定排程。

```python
from langgraph_sdk import get_client

client = get_client(url="https://your-deployment.example.com")
jobs = await client.crons.search()
print(jobs)

# 確認要停止的排程 ID 後再執行
# await client.crons.delete("要停止的排程 ID")
```
