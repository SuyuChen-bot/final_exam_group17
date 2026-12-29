import os
from dotenv import load_dotenv
from groq import Groq
from config import CLUBS, MODEL_NAME

load_dotenv()

SYSTEM_PROMPT = (
    f"你是社團活動報名解析助手。可選社團只有：{'、'.join(CLUBS)}。"
    "請根據使用者輸入，只回覆一行，格式為：社團|人數。"
    "例如：吉他社|2。"
    "若無法判斷社團，社團欄位請填「未知」；若無法判斷人數，人數欄位請填「0」。"
    "沒有寫人數時，人數為 1。"
    "不要輸出任何多餘文字或標點符號。"
)


def parse_ai_response(raw_text: str) -> tuple[str, int | None]:
    """將 '社團|人數' 字串解析為 (社團, 人數)"""
    if not raw_text or "|" not in raw_text:
        return "未知", None

    first_line = raw_text.strip().splitlines()[0]
    parts = [p.strip() for p in first_line.split("|", 1)]
    club_raw, count_raw = parts[0], parts[1]

    club = club_raw if club_raw in CLUBS else "未知"

    try:
        # 確保為純整數（排除浮點數或非數字字串）
        if "." in count_raw:
            count = None
        else:
            count = int(count_raw)
    except ValueError:
        count = None

    return club, count


def call_groq_ai(content: str) -> tuple[str, int | None]:
    """呼叫 Groq API 並解讀回傳結果"""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Missing GROQ_API_KEY")

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": content},
        ],
        temperature=0,
    )
    reply = response.choices[0].message.content or ""
    return parse_ai_response(reply)


def fake_parse_registration(content: str) -> tuple[str, int | None]:
    """假的 AI（供單元測試與無 API Key 環境使用）"""
    found_club = "未知"
    for c in CLUBS:
        if c in content:
            found_club = c
            break

    found_count = None
    for token in content.replace("人", " ").replace("個", " ").split():
        if token.isdigit():
            found_count = int(token)
            break

    if found_count is None:
        for ch in content:
            if ch.isdigit():
                found_count = int(ch)
                break

    return found_club, found_count
