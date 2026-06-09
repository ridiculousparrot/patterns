from abc import ABC, abstractmethod


class Notification(ABC):
    @abstractmethod
    def send(self, message: str):
        pass


class EmailNotification(Notification):
    def send(self, message: str):
        print(f"Enviando EMAIL: {message}")


class SMSNotification(Notification):
    def send(self, message: str):
        print(f"Enviando SMS: {message}")


class PushNotification(Notification):
    def send(self, message: str):
        print(f"Enviando PUSH: {message}")


class NotificationFactory:
    @staticmethod
    def create_notification(notification_type: str) -> Notification:
        if notification_type == "email":
            return EmailNotification()
        elif notification_type == "sms":
            return SMSNotification()
        elif notification_type == "push":
            return PushNotification()
        else:
            raise ValueError("Tipo de notificação inválido")
