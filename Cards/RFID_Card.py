from dataclasses import dataclass

from Cards.PrivelegeLevel import PrivilegeLevel


@dataclass
class RFIDCard:
    """
    Represents a physical RFID card and its assigned access level.
    """
    student_id : str
    number : str
    image_hash : str
    privilege : PrivilegeLevel

