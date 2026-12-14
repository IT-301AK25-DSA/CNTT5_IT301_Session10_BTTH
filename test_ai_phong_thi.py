"""Test do trợ lý AI viết kèm ai_phong_thi.py. Chạy: python -m pytest -q test_ai_phong_thi.py

Thêm test của em ở cuối tệp, tên bắt đầu bằng test_em_.
"""
from ai_phong_thi import move_all_to_backup, note, peek_next, waiting_position
from phong_thi import ExamRoom, arrive, recent_log


def room_waiting(codes):
    room = ExamRoom(capacity=2, log_size=5)
    for code in codes:
        room.waiting.append(code)
    return room


def test_note_writes_line():
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    assert "SU_CO HV2001" in room.log
    assert "SU_CO HV2002" in room.log
    assert len(room.log) == 2


def test_peek_next():
    room = room_waiting(["HV2001", "HV2002"])
    assert peek_next(room) == "HV2001"
    assert len(room.waiting) == 2


def test_move_all_to_backup():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_waiting_position():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert waiting_position(room, "HV2001") == 1
    assert waiting_position(room, "HV2003") == 3
    assert waiting_position(room, "HV9999") is None


def test_em_note_dung_thu_tu_va_gioi_han_log():
    room = ExamRoom(capacity=2, log_size=3)
    arrive(room, "HV2001")
    arrive(room, "HV2002")
    arrive(room, "HV2003")
    note(room, "SU_CO HV2001")
    assert list(room.log) == ["DEN HV2002", "DEN HV2003", "SU_CO HV2001"]
    assert recent_log(room, 2) == ["SU_CO HV2001", "DEN HV2003"]


def test_em_peek_next_hang_cho_rong():
    room = ExamRoom(capacity=2, log_size=5)
    assert peek_next(room) is None


def test_em_move_all_to_backup_giu_thu_tu_va_lam_rong():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_em_waiting_position_hang_cho_rong():
    room = room_waiting([])
    assert waiting_position(room, "HV2001") is None
