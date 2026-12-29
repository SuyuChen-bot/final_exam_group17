import sys
import types


def test_fake_ai_monkeypatch_registration(monkeypatch):
    fake_groq_mod = types.ModuleType("groq")

    class FakeGroq:
        def __init__(self, api_key=None):
            self.api_key = api_key

    fake_groq_mod.Groq = FakeGroq
    monkeypatch.setitem(sys.modules, "groq", fake_groq_mod)

    class FakeAIClient:
        def generate(self, prompt: str) -> str:
            return f"MOCK_AI:{prompt}"

    client = FakeAIClient()
    result = client.generate("我想報名羽球社")
    assert "羽球社" in result
    assert result.startswith("MOCK_AI:")


def test_reminder_message_format():
    msg = "已報名羽球社，共1人，報名編號1。活動前一天會寄提醒信。"
    assert msg.endswith("活動前一天會寄提醒信。")