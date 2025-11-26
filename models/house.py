from models.room import Room


class House:
    def __init__(self, num_rooms: int, num_bad: int):
        self.num_rooms = num_rooms
        self.num_bad = num_bad
        self.rooms: list[Room] = []

    def create_rooms(self):
        for room in range(self.num_rooms):
            self.rooms.append(Room(self.num_bad))
        return self.rooms




