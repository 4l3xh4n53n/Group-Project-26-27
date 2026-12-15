from dataclasses import dataclass

from Cards.PrivelegeLevel import PrivilegeLevel
from DB.Database import edit_rfid, add_rfid


@dataclass
class RFIDCard:
    """
    Represents a physical RFID card and its assigned access level.
    """
    student_id : str
    rfid_number : str
    image_hash : str
    privilege : PrivilegeLevel


    def __setattr__(self, name: str, value) -> None:
        super().__setattr__(name, value)
        edit_rfid(self.student_id, **{name: value})


    def save(self):
        add_rfid(
            student_id = self.student_id,
            rfid_number = self.rfid_number,
            image_hash = self.image_hash,
            privilege = self.privilege
        )
