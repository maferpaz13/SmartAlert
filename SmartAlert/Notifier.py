from abc import ABC, abstractmethod
    
class Notifier(ABC):
    @abstractmethod
    def send(self, message: str):
        pass

class EmailNotifier(Notifier):
    def send(self, message: str):
        print(f"[EMAIL] Enviando alerta: {message}")

class SMSNotifier(Notifier):
    def send(self, message: str):
        print(f"[SMS] Enviando alerta urgente: {message}")

class NotifierFactory:
    """Fábrica que decide qué tipo de notificador crear."""
    @staticmethod
    def get_notifier(type: str) -> Notifier:
        if type == "email":
            return EmailNotifier()
        if type == "sms":
            return SMSNotifier()
        raise ValueError("Tipo de notificador no soportado")