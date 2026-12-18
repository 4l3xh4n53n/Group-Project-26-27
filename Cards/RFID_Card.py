from dataclasses import dataclass

from Cards.PrivelegeLevel import PrivilegeLevel
from DB.Database import edit_rfid, add_rfid, get_rfid, remove_rfid


@dataclass
class RFIDCard:
    """
    Represents a physical RFID card and its assigned access level.
    """
    student_id : str
    rfid_number : str
    image_hash : str
    privilege : PrivilegeLevel


    def verify_face(self):
        """
        Facial verification is not yet implemented
        :return: None
        """
        pass


    def has_privilege(self, privilege : PrivilegeLevel) -> bool:
        """
        Checks if a given privilege level is equal to, or higher than the users privilege level
        :param privilege: The privilege to compare to the users privilege
        :return: None
        """
        return self.privilege >= privilege


    def delete(self):
        """
        Removes the RFIDCard entry from the database
        :return: None
        """
        remove_rfid(self.student_id)


    @classmethod
    def from_database(cls, rfid_num : str) -> RFIDCard | None:
        """
        Searches the database for the rfid_card id and turns the data into an object
        :param rfid_num: rfid_number
        :return: RFID_Card or None (if the rfid_num cannot be found)
        """
        database_result = get_rfid(rfid_num=rfid_num)
        if not database_result:
            return None
        return cls.from_row(database_result[0])


    @classmethod
    def from_row(cls, row : tuple[str, str, str, int]) -> RFIDCard:
        """
        Creates an RFIDCard object from a given row
        :param row: Database row (student_id, rfid_number, image_hash, privilege_level)
        :return: RFID_Card
        """
        return cls(
            student_id = row[0],
            rfid_number = row[1],
            image_hash = row[2],
            privilege = PrivilegeLevel(row[3])
        )


    def save(self):
        """
        Saves the new RFIDCard to the database, or edits the database entry if the data has changed.
        :return: None
        """
        if not get_rfid(student_id=self.student_id):

            add_rfid(
                student_id = self.student_id,
                rfid_number = self.rfid_number,
                image_hash = self.image_hash,
                privilege = self.privilege.value
            )

        else:
            edit_rfid(
                student_id=self.student_id,
                rfid_number=self.rfid_number,
                image_hash=self.image_hash,
                privilege_level=self.privilege.value
            )

