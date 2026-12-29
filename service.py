from typing import Callable
from config import CLUBS, MAX_QUOTA, MIN_PEOPLE, MAX_PEOPLE, MAX_CONTENT_LEN, DB_NAME
import db
from ai_service import call_groq_ai


def register_activity(
    name: str,
    content: str,
    ai_parser: Callable[[str], tuple[str, int | None]] = call_groq_ai,
    db_path: str = DB_NAME,
) -> str:
    # 1. 姓名是空白（先去掉前後空白）
    clean_name = (name or "").strip()
    if not clean_name:
        return "請填寫姓名。"

    # 2. 報名內容是空白或只有空格
    if not content or not content.strip():
        return "請輸入報名內容。"

    # 3. 報名內容超過 100 字
    if len(content) > MAX_CONTENT_LEN:
        return f"內容太長，請在 {MAX_CONTENT_LEN} 字以內。"

    # 4. AI 呼叫失敗
    try:
        club, count = ai_parser(content)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。"

    # 5. 社團是未知
    if club not in CLUBS:
        return "請說明要報名哪個社團（例如：吉他社、熱舞社）。"

    # 6. 人數不是 1–5 的整數
    if not isinstance(count, int) or isinstance(count, bool) or not (MIN_PEOPLE <= count <= MAX_PEOPLE):
        return f"每次報名 {MIN_PEOPLE} 到 {MAX_PEOPLE} 人。"

    # 7. 同一個姓名已經報名過這個社團
    if db.has_registered(clean_name, club, db_path=db_path):
        return f"{clean_name}已經報名過{club}了。"

    # 8. 剩餘名額不夠
    registered = db.get_club_registered_count(club, db_path=db_path)
    remaining = MAX_QUOTA - registered
    if count > remaining:
        return f"{club}只剩 {remaining} 個名額。"

    # 9. 成功
    reg_id = db.insert_registration(clean_name, club, count, db_path=db_path)
    return f"已報名{club}，共{count}人，報名編號{reg_id}。活動前一天會寄提醒信。"


def get_quota_table(db_path: str = DB_NAME) -> list[list]:
    """回傳各社團名額表格資料：[社團, 已報名人數, 剩餘名額]"""
    rows = []
    for club in CLUBS:
        registered = db.get_club_registered_count(club, db_path=db_path)
        remaining = MAX_QUOTA - registered
        rows.append([club, registered, remaining])
    return rows


def cancel_registration(reg_id_input, db_path: str = DB_NAME) -> str:
    """取消報名"""
    raw = str(reg_id_input).strip() if reg_id_input is not None else ""
    if not raw.isdigit():
        return f"找不到 {raw} 號報名。"

    reg_id = int(raw)
    record = db.get_registration_by_id(reg_id, db_path=db_path)
    if not record:
        return f"找不到 {reg_id} 號報名。"

    _, _, club, count = record
    db.delete_registration(reg_id, db_path=db_path)
    return f"已取消 {reg_id} 號報名，{club}釋出 {count} 個名額。"
