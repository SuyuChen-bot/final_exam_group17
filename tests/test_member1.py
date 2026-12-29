import ai_service
import db
import service


def test_member1_register_success(tmp_path):
    test_db = str(tmp_path / "test_member1.db")
    db.init_db(db_path=test_db)

    msg = service.register_activity(
        name="陳素宥",
        content="我想報名吉他社，我們 2 個人",
        ai_parser=ai_service.fake_parse_registration,
        db_path=test_db,
    )

    assert "已報名吉他社，共2人" in msg
    assert "活動前一天會寄提醒信" in msg
