from abc import ABC, abstractmethod


class Notification(ABC):

    @abstractmethod
    def send(self) -> None:
        pass


class EmailNotification(Notification):

    def send(self) -> None:
        print("Email sent")


class SmsNotification(Notification):

    def send(self) -> None:
        print("Sms sent")


def send_notification(notification: Notification) -> None:
    notification.send()


email = EmailNotification()
sms = SmsNotification()

send_notification(email)
send_notification(sms)