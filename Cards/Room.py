from dataclasses import dataclass

from DB.Database import get_rooms, add_room, edit_room


@dataclass
class Room:
    """
    Represents a physical room
    Attributes:
        - room_no the room number, a key value
        - room_name how the room is known in the building, i.e. 1a, storeroom, etc
        - student_ids a list of all student ids currently allowed in the room
    """

    room_no: int
    room_name: str
    student_ids: list[str]


    def add_student(self, student_id: str) -> None:
        """
        Adds a student to the list of students allowed in a room, performs error checking to stop students appearing
        twice
        :param student_id: ID of student to add to room
        :return: None
        """
        if student_id not in self.student_ids:
            self.student_ids.append(student_id)


    def remove_student(self, student_id: str) -> None:
        """
        Removes a student from the list of students allowed in a room, perform error checking to ensure student exists
        in the room before removal
        :param student_id: ID of student to remove from the room
        :return: None
        """
        if student_id in self.student_ids:
            self.student_ids.remove(student_id)


    def is_student_in_room(self, student_id: str) -> bool:
        """
        Given a student ID, it checks if they are allowed in the room
        :param student_id: the students ID
        :return:
        """
        return student_id in self.student_ids


    @classmethod
    def from_row(cls, row: tuple[int, str, list[str]]) -> Room:
        """
        Creates a Room object from a database row
        :param row: a database row (room_no, room_name, list of student ids)
        :return: Room
        """
        return cls(
            room_no = row[0],
            room_name = row[1],
            student_ids = row[2]
        )


    @classmethod
    def from_database(cls, room_no: str) -> Room:
        """
        Gets Room information from the database and automatically creates a Room object
        :param room_no: the room number
        :return: Room
        """
        database_result = get_rooms(room_no=room_no)
        if not database_result:
            return None
        return cls.from_row(database_result[0])



    def save(self):
        """
        Saves a new Rooms information into the database, or edits the database entry if data is changes
        :return: None
        """
        if not get_rooms(room_no=self.room_no):
            add_room(
                room_no=self.room_no,
                room_name=self.room_name,
                students=self.student_ids
            )
        else:
            edit_room(
                room_no=self.room_no,
                room_name=self.room_name,
                students=self.student_ids
            )
            pass

