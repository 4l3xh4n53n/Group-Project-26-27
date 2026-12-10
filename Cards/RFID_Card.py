from dataclasses import dataclass

from Cards.PrivelegeLevel import PrivilegeLevel


@dataclass
class RFIDCard:
    """
    Represents a physical RFID card and its assigned access level.
    """
    number : int
    college_id : str
    privilege : PrivilegeLevel

