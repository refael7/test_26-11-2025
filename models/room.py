from models.soldier import Soldier
from models.manager import Manager

class Room:
    def __init__(self, num_bad):
        self.num_bad= num_bad
        self.soldier=list[Soldier]

    # def add_8_soldier(self,):
    #     for i in range(8):
    #         if len(self.soldier)<=8:
    #             self.soldier.append(Manager.add_soldier())
