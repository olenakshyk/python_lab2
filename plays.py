import datetime
import random

from theatre import Hall

class Play:
    def __init__(self, name, description, genre, director, cast):
        self.__name = name
        self.__description = description
        self.__genre = genre
        self.__director = director
        self.__cast = cast

    def perform(self):
        print(f"Performing play {self.__name}")

    def add_actor(self, actor):
        self.__cast.append(actor)

    @property
    def name(self):
        return self.__name


class Schedule:
    def __init__(self, datetime, play: Play, hall: Hall, ticket_price):
        self.__datetime = datetime
        self.__play = play
        self.__hall = hall
        self.__available_tickets = hall.capacity
        self.__ticket_price = ticket_price

    @property
    def play(self):
        return self.__play

    def sell_ticket(self):
        if self.__available_tickets > 0:
            self.__available_tickets -= 1
            return True
        else:
            return False

    @property
    def datetime(self):
        return self.__datetime

    def show_info(self):
        print(f"Date: {self.__datetime}, play: {self.__play.name}, hall: {self.__hall}")


class ScheduleService:
    @staticmethod
    def add_play_to_timetable(play, theatre):
        actor = random.choice(theatre.actors)
        play.add_actor(actor)
        actor.add_exp()
        hall = random.choice(theatre.halls)
        sch = Schedule(datetime.datetime.now() + datetime.timedelta(random.randint(2, 10)), play, hall, random.randint(0, 1000))
        theatre.add_schedule(sch)
