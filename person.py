from plays import Play, ScheduleService
from tickets import TicketService
from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, birthdate):
        self._name = name
        self._birthdate = birthdate

    @abstractmethod
    def show_info(self):
        pass

class Actor(Person):
    def __init__(self, name, birthdate):
        super().__init__(name, birthdate)
        self.__experience = 0

    def add_exp(self):
        self.__experience += 1

    def show_info(self):
        print(f"Name: {self._name}, Experience: {self.__experience}")

class Director(Person):
    def __init__(self, name, birthdate, awards, theatre):
        super().__init__(name, birthdate)
        self.__awards = awards
        self.__salary = -2000
        self.__theatre = theatre

    def create_play(self, name, description, genre):
        new_play = Play(name, description, genre, self, [])
        ScheduleService.add_play_to_timetable(new_play, self.__theatre)
        self.__salary += 1000

    def show_info(self):
        print(f"Name: {self._name}, Salary: {self.__salary}, Awards: {self.__awards}")

    @property
    def theatre(self):
        return self.__theatre

    @theatre.setter
    def theatre(self, theatre):
        self.__theatre = theatre


class Client(Person):
    def __init__(self, name, birthdate):
        super().__init__(name, birthdate)
        self.__tickets = []

    def buy_ticket(self, play, theatre):
        ticket = TicketService.sell_ticket(play, self, theatre)
        if ticket is not None:
            self.__tickets.append(ticket)

    def show_info(self):
        print(f"Name: {self._name}, Tickets: {len(self.__tickets)}")