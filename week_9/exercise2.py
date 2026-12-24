from exercise1 import Ticket
class Agent:
    def __init__(self, name: str, agent_id: int) -> None:
        self.name = name
        self.agent_id = agent_id

# class Ticket:
#     def __init__(self, subject: str, assigned_agent : Agent | None = None):
#         self.subject = subject
#         self.assigned_agent = assigned_agent

my_agent = Agent("Pratham",101)

my_ticket = Ticket("Login issues",my_agent)

print(my_ticket.assigned_agent.name)
print(my_ticket.subject)
        
        



