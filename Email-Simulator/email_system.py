
import datetime


class Email:
    def __init__(self, sender, receiver, subject, body):
        self.sender = sender
        self.receiver = receiver
        self.subject = subject
        self.body = body
        self.timestamp = datetime.datetime.now()
        self.read = False

    def mark_as_read(self):
        self.read = True

    def display_full_email(self):
        self.mark_as_read()

        print(f"\n{' Email ':-^40}")
        print(f"{'From:':<12}{self.sender.name}")
        print(f"{'To:':<12}{self.receiver.name}")
        print(f"{'Subject:':<12}{self.subject}")
        print(
            f"{'Received:':<12}"
            f"{self.timestamp.strftime('%Y-%m-%d %H:%M')}"
        )
        print(f"{'Body:':<12}{self.body}")
        print(f"{'':-^40}\n")

    def __str__(self):
        status = "Read" if self.read else "Unread"
        time = self.timestamp.strftime("%Y-%m-%d %H:%M")

        return (
            f"[{status:<6}] "
            f"From: {self.sender.name:<10} | "
            f"Subject: {self.subject[:25]:<25} | "
            f"Time: {time}"
        )


class Inbox:
    def __init__(self):
        self.emails = []

    def receive_email(self, email):
        self.emails.append(email)

    def list_emails(self):
        if not self.emails:
            print("Your inbox is empty.\n")
            return

        print("\nYour Emails:")
        print("-" * 85)

        for number, email in enumerate(self.emails, start=1):
            print(f"{number:>2}. {email}")

        print("-" * 85)
        print(f"Total emails: {len(self.emails)}")
        print(f"Unread emails: {self.unread_count()}\n")

    def unread_count(self):
        return sum(not email.read for email in self.emails)

    def get_email(self, number):
        """Return an email using 1-based numbering, or None."""
        if not isinstance(number, int) or number < 1:
            return None

        if number > len(self.emails):
            return None

        return self.emails[number - 1]

    def read_email(self, number):
        email = self.get_email(number)

        if email is None:
            print("Invalid email number or inbox is empty.\n")
            return False

        email.display_full_email()
        return True

    def delete_email(self, number):
        email = self.get_email(number)

        if email is None:
            print("Invalid email number or inbox is empty.\n")
            return False

        del self.emails[number - 1]
        print("Email deleted.\n")
        return True

    def search_by_subject(self, keyword):
        """Find emails whose subjects contain the keyword."""
        keyword = keyword.lower()

        return [
            email for email in self.emails
            if keyword in email.subject.lower()
        ]


class User:
    def __init__(self, name):
        self.name = name
        self.inbox = Inbox()

    def send_email(self, receiver, subject, body):
        email = Email(
            sender=self,
            receiver=receiver,
            subject=subject,
            body=body
        )

        receiver.inbox.receive_email(email)
        print(f"Email sent from {self.name} to {receiver.name}!\n")

    def check_inbox(self):
        print(f"\n{self.name}'s Inbox:")
        self.inbox.list_emails()

    def read_email(self, number):
        return self.inbox.read_email(number)

    def delete_email(self, number):
        return self.inbox.delete_email(number)

    def search_emails(self, keyword):
        results = self.inbox.search_by_subject(keyword)

        if not results:
            print(f"No emails found containing '{keyword}'.\n")
            return

        print(f"\nSearch results for '{keyword}':")
        for number, email in enumerate(results, start=1):
            print(f"{number:>2}. {email}")

