import datetime

class Theatre:
    def __init__(self, name, city, address, phone, timetable: list, halls, actors):
        self.__name = name
        self.__city = city
        self.__address = address
        self.__phone = phone
        self.__halls = halls
        self.__timetable = timetable
        self.__actors = actors

    def get_schedule(self, play):
        return next((sch for sch in self.__timetable if sch.play == play), None)

    def add_schedule(self, sch):
        self.__timetable.append(sch)

    def show_timetable(self):
        [sch.show_info() for sch in self.__timetable]

    @property
    def actors(self):
        return self.__actors

    @property
    def halls(self):
        return self.__halls

    def announce(self):
        sch = min(self.__timetable, key = lambda x: (x.datetime - datetime.datetime.now()).total_seconds())
        sch.play.announce()
        print(f"On {sch.datetime}")
        self.__timetable = list(filter(lambda x: (x.datetime - datetime.datetime.now()).total_seconds() > 0, self.__timetable))


class Hall:
    def __init__(self, name, capacity):
        self.__name = name
        self.__capacity = capacity

    @property
    def capacity(self):
        return self.__capacity

    def __str__(self):
        return self.__name