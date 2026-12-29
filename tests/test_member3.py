import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from ai_service import fake_parse_registration
from service import register_activity


def test_fake_ai_unknown_club():
    """測試假 AI 遇到未開放社團時回傳提示訊息"""
    result = register_activity(
        name="王小明",
        content="我要報名游泳社2人",
        ai_parser=fake_parse_registration,
    )
    assert result == "請說明要報名哪個社團（例如：吉他社、熱舞社）。"


def test_fake_ai_people_out_of_range():
    """測試報名動漫社人數超過上限（1-5人）"""
    result = register_activity(
        name="王小明",
        content="我要報名動漫社9人",
        ai_parser=fake_parse_registration,
    )
    assert result == "每次報名 1 到 5 人。"


def test_fake_ai_exception_handling():
    """測試 AI 呼叫失敗時的錯誤處理"""
    def broken_ai(_content: str):
        raise RuntimeError("mock AI error")

    result = register_activity(
        name="王小明",
        content="我要報名動漫社2人",
        ai_parser=broken_ai,
    )
    assert result == "AI 暫時無法回應，請稍後再試。"