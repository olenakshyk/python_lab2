from theatre import Theatre, Hall
from plays import Play, ScheduleService
from person import Actor, Director, Client
from auction import CharitablePlay

import datetime
actors = [Actor("Alice", "1990-05-01"), Actor("Bob", "1985-03-12")]
halls = [Hall("Main Hall", 100), Hall("Small Hall", 50)]
theatre = Theatre("Grand Theatre", "Kyiv", "Shevchenko St 1", "+380123456789", timetable=[], halls=halls, actors=actors)
director = Director("Charlie", "1975-08-20", awards=["Best Director"], theatre=None)
director2 = Director("Олександр Хоменко", "1986-03-09", ["i like the album :)"], theatre)
actors2 = [Actor("МУР", "2022-05-01")]
director.theatre = theatre
director.create_play("Hamlet", "Tragedy by Shakespeare", "Tragedy")

play2 = Play("Ти [Романтика]", "Опера присвячена митцям Розстріляного відродження", "Tragedy", director2, actors2)
ScheduleService.add_play_to_timetable(play2, theatre)
theatre.announce()

client = Client("Diana", "2000-01-01")
client.buy_ticket(play2, theatre)

print("\n--- Theatre Schedule ---")
theatre.show_timetable()

print("\n--- Client Info ---")
client.show_info()
print("\n--- Director Info ---")
director2.show_info()
print("\n--- Actors Info ---")
actors2[0].show_info()

charity_lots = ["Painting", "Statue", "Sasha's sweater"]
charity_play = CharitablePlay(charity_lots, "Fund", "Ребелія [1991]", "вистава, присвячені діяльності українських шістдесятників та здобуттю Україною незалежності", "Tragedy", director2, actors2)

print("\n--- Performing Charitable Play ---")
charity_play.perform()