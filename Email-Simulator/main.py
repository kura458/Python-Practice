
from email_system import User


def main():
    # Create users
    tory = User("Tory")
    ramy = User("Ramy")

    # Send emails
    tory.send_email(
        ramy,
        "Hello",
        "Hi Ramy, just saying hello!"
    )

    ramy.send_email(
        tory,
        "Re: Hello",
        "Hi Tory, hope you are fine."
    )

    tory.send_email(
        ramy,
        "Quarterly budget review",
        "The meeting is moved to Friday."
    )

    # 1. Ramy checks his inbox
    print("\n========== FIRST INBOX CHECK ==========")
    ramy.check_inbox()

    # 2. Ramy reads the first email
    print("\n========== READ FIRST EMAIL ==========")
    ramy.read_email(1)

    # 3. Ramy checks his inbox again
    print("\n========== SECOND INBOX CHECK ==========")
    ramy.check_inbox()

    # 4. Ramy deletes the first email
    print("\n========== DELETE FIRST EMAIL ==========")
    ramy.delete_email(1)

    # 5. Ramy checks his inbox one last time
    print("\n========== FINAL INBOX CHECK ==========")
    ramy.check_inbox()

    # 6. Demonstrate searching by subject
    print("\n========== SEARCH EMAILS ==========")
    ramy.search_emails("budget")


if __name__ == "__main__":
    main()
