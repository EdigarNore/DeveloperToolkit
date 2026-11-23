from abc import ABC, abstractmethod


class NotificationService(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailService(NotificationService):
    def send(self, message):
        print("Email sent:", message)


class SMSService(NotificationService):
    def send(self, message):
        print("SMS sent:", message)


class User:
    def __init__(self, notification_service):
        self.notification_service = notification_service

    def notify(self, message):
        self.notification_service.send(message)


email = EmailService()
sms = SMSService()

user1 = User(email)
user2 = User(sms)

user1.notify("Welcome to our platform!")
user2.notify("Your verification code is 1234.")
