from Observer import Observer
from Notifier import NotifierFactory

class Department(Observer):
    def __init__(self, name: str, notifier_type: str):
        self.name = name
        self.notifier = NotifierFactory.get_notifier(notifier_type)

    def update(self, message: str):
        print(f"Notificando al Departamento de {self.name}...")
        self.notifier.send(message)