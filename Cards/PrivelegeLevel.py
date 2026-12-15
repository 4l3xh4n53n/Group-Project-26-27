from enum import Enum


class PrivilegeLevel(Enum):
    """
    Access privilege levels stored as integers in the database.
    """
    TEACHER = 0
    STUDENT = 1
    ADMINISTRATOR = 2

