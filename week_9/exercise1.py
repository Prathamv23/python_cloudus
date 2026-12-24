from datetime import datetime
from exercise2 import Agent


class Ticket:
    def __init__(self,subject : str ,priority : str ,status : str, assigned_to : Agent,created_at : datetime) -> None:
        self.subject: str = subject
        self.priority: str = priority
        self.status: str = status
        self.assigned_to: Agent = assigned_to
        self.created_at: datetime = created_at

    def summary(self) -> str:
        return f"{self.subject} , {self.priority} , {self.status} , {self.created_at}"

my_ticket = Ticket("Network Driver failed","High","Closed",datetime.now())

print(my_ticket.summary())
        