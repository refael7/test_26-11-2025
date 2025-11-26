from models.house import House
from models.soldier import Soldier


class Manager:
    def __init__(self,num_hose):
        self.soldiers: list[Soldier] = []
        self.house: list[House] = []
        self.add_house(num_hose)

    def add_soldier(self, soldier: list[list[str]]):
        for i in range(len(soldier)):
            self.soldiers.append(Soldier(soldier[i][0],soldier[i][1],soldier[i][2],soldier[i][3],soldier[i][4],soldier[i][5]))
        self.sort_by_distance(self.soldiers)

        return self.soldiers


    def add_house(self, num: int):
        for i in range(num):
            self.house.append(House(10,8))
        return self.house

    def sort_by_distance(self,sort_solider: list[Soldier]):
        return sorted(sort_solider, key=lambda soldier: soldier.distance)


    # def soldier_deployment(self):








