from plays import Schedule

class TicketService:
    @staticmethod
    def sell_ticket(play, client, theatre):
        sch = theatre.get_schedule(play)
        if sch is not None:
            if sch.sell_ticket():
                return Ticket(client, sch)
            else:
                print("There are no tickets to sell")
                return None
        else:
            print("There are no such play")
            return None

class Ticket:
    def __init__(self, client, schedule: Schedule):
        self.__client = client
        self.__schedule = schedule

    def show_info(self):
        self.__client.show_info()
        self.__schedule.show_info()