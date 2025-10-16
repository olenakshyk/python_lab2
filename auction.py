from plays import Play
from random import randint

class Auction:
    def __init__(self, lots, charity):
        self._lots = lots
        self._funds = 0
        self._charity = charity

    def sell_lot(self, lot):
        print(f"Lot: {lot}")
        price = randint(100, 10000)
        self._funds += price
        print(f"Selling for {price}")

class CharitablePlay(Auction, Play):
    def __init__(self, lots, charity, name, description, genre, director, cast):
        Auction.__init__(self, lots, charity)
        Play.__init__(self, name, description, genre, director, cast)

    def perform(self):
        print(f"Performing charitable play {self.name}")
        print(f"Charity: {self._charity}")
        list(map(self.sell_lot, self._lots))
        print(f"Funds raised: {self._funds}")