
import unittest

from email_system import User, Email, Inbox


class TestEmailSystem(unittest.TestCase):

    def setUp(self):
        self.tory = User("Tory")
        self.ramy = User("Ramy")

        self.tory.send_email(
            self.ramy,
            "Hello",
            "Hi Ramy!"
        )

        self.tory.send_email(
            self.ramy,
            "Budget Review",
            "The meeting is on Friday."
        )

    def test_email_is_received(self):
        self.assertEqual(len(self.ramy.inbox.emails), 2)

    def test_email_initially_unread(self):
        email = self.ramy.inbox.emails[0]
        self.assertFalse(email.read)

    def test_read_email(self):
        result = self.ramy.read_email(1)

        self.assertTrue(result)
        self.assertTrue(self.ramy.inbox.emails[0].read)

    def test_unread_count(self):
        self.assertEqual(self.ramy.inbox.unread_count(), 2)

        self.ramy.read_email(1)

        self.assertEqual(self.ramy.inbox.unread_count(), 1)

    def test_delete_email(self):
        result = self.ramy.delete_email(1)

        self.assertTrue(result)
        self.assertEqual(len(self.ramy.inbox.emails), 1)
        self.assertEqual(
            self.ramy.inbox.emails[0].subject,
            "Budget Review"
        )

    def test_delete_invalid_email(self):
        result = self.ramy.delete_email(10)

        self.assertFalse(result)
        self.assertEqual(len(self.ramy.inbox.emails), 2)

    def test_read_invalid_email(self):
        result = self.ramy.read_email(10)

        self.assertFalse(result)
        self.assertEqual(self.ramy.inbox.unread_count(), 2)

    def test_search_by_subject(self):
        results = self.ramy.inbox.search_by_subject("budget")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].subject, "Budget Review")

    def test_search_is_case_insensitive(self):
        results = self.ramy.inbox.search_by_subject("BUDGET")

        self.assertEqual(len(results), 1)

    def test_search_missing_subject(self):
        results = self.ramy.inbox.search_by_subject("Meeting cancelled")

        self.assertEqual(results, [])

    def test_empty_inbox(self):
        empty_user = User("Empty")
        self.assertEqual(empty_user.inbox.unread_count(), 0)
        self.assertEqual(len(empty_user.inbox.emails), 0)

    def test_email_sender_and_receiver(self):
        email = self.ramy.inbox.emails[0]

        self.assertEqual(email.sender.name, "Tory")
        self.assertEqual(email.receiver.name, "Ramy")


if __name__ == "__main__":
    unittest.main()
