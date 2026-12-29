# AI 社團活動報名系統

使用 Gradio、SQLite 與 Groq API 打造的社團活動報名系統。

## 系統架構

- `config.py`：設定層（社團清單、名額上限、人數範圍、字數上限、模型名稱、資料庫檔名）。
- `ai_service.py`：AI 呼叫與解讀層（讀取 API key、呼叫 Groq `openai/gpt-oss-20b`、解析回覆格式、提供假的 AI）。
- `db.py`：資料層（SQLite 建表、新增、刪除、查詢報名紀錄與各社團人數統計）。
- `service.py`：應用邏輯層（輸入驗證、依序檢查與訊息、名額計算、同名同社團防重）。
- `app.py`：介面層（Gradio 網頁，分報名、各社團名額、取消報名三區）。