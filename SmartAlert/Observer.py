from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, message: str):
        pass

class AlertSystem:
    """El 'Sujeto' que mantiene la lista de observadores."""
    def __init__(self):
        self._observers = []

    def subscribe(self, observer: Observer):
        self._observers.append(observer)

    def notify_all(self, message: str):
        for observer in self._observers:
            observer.update(message)