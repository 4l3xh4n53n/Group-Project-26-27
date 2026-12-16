import pytest

from DB.Database import (
    create_database,
    add_rfid,
    add_log,
    add_room,
    edit_rfid,
    edit_room,
    remove_rfid,
    remove_log,
    remove_room,
    get_rfid,
    get_scan_log,
    get_rooms,
)
class TestDatabase:

    @pytest.fixture
    def test_db(self, tmp_path):
        db_file = tmp_path / "test_access.db"
        create_database(db_file)  # Ensure create_database accepts db_path too
        return db_file


    @pytest.mark.parametrize("student_id, rfid_number, image_hash, privilege, expected", [])
    def test_add_rfid(self, test_db, student_id, rfid_number, image_hash, privilege, expected):
        pass


    @pytest.mark.parametrize("room_no, rfid, rfid_pass_fail, face_hash, face_pass_fail, expected", [])
    def test_add_log(self, test_db, room_no, rfid, rfid_pass_fail, face_hash, face_pass_fail, expected):
        pass


    @pytest.mark.parametrize("room_no, room_name, students, expected", [])
    def test_add_room(self, test_db, room_no, room_name, students, expected):
        pass


    @pytest.mark.parametrize("student_id, rfid_number, image_hash, privilege_level, expected", [])
    def test_edit_rfid(self, test_db, student_id, rfid_number, image_hash, privilege_level, expected):
        pass


    @pytest.mark.parametrize("room_no, room_name, students, expected", [])
    def test_edit_room(self, test_db, room_no, room_name, students, expected):
        pass


    @pytest.mark.parametrize("student_id, expected", [])
    def test_remove_rfid(self, test_db, student_id, expected):
        pass


    @pytest.mark.parametrize("scan_attempt, expected", [])
    def test_remove_log(self, test_db, scan_attempt, expected):
        pass


    @pytest.mark.parametrize("room_no, expected", [])
    def test_remove_room(self, test_db, room_no, expected):
        pass


    @pytest.mark.parametrize("student_id, expected", [])
    def test_get_rfid(self, test_db, student_id, expected):
        pass


    @pytest.mark.parametrize("expected", [])
    def test_get_scan_log(self, test_db, expected):
        pass


    @pytest.mark.parametrize("room_no, expected", [])
    def test_get_rooms(self, test_db, room_no, expected):
        pass

