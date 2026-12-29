import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from ai_service import fake_parse_registration, parse_ai_response
from service import register_activity


def test_fake_ai_parse_volunteer_club():
    """測試假 AI 可正確解析志工社與人數"""
    club, count = fake_parse_registration("我想報名志工社3人")
    assert club == "志工社"
    assert count == 3


def test_fake_ai_zero_people():
    """測試人數為 0 時會被擋下"""
    result = register_activity(
        name="陳小華",
        content="志工社0人",
        ai_parser=fake_parse_registration,
    )
    assert result == "每次報名 1 到 5 人。"


def test_empty_name_and_long_content():
    """測試空白姓名與超過 100 字內容的檢查"""
    assert register_activity("   ", "志工社2人", ai_parser=fake_parse_registration) == "請填寫姓名。"
    assert register_activity("陳小華", "a" * 101, ai_parser=fake_parse_registration) == "內容太長，請在 100 字以內。"


def test_parse_ai_response_format():
    """測試 AI 回覆字串解析（含無效格式）"""
    assert parse_ai_response("志工社|2") == ("志工社", 2)
    assert parse_ai_response("格式錯誤沒有分隔線") == ("未知", None)