
# Email Simulator

A Python email simulation project demonstrating object-oriented
programming, email communication, and inbox management.

## Features

- Create users
- Send emails between users
- Receive emails in an inbox
- Display inbox messages
- Read emails
- Automatically mark emails as read
- Delete emails
- Count unread emails
- Search emails by subject
- Display email timestamps
- Validate email numbers

## Project Structure

```text
Email-Simulator/
├── email_system.py
├── main.py
├── tests.py
└── README.md
```

## Requirements

- Python 3.10+
- No external libraries required

## Run the Application

```bash
python main.py
```

## Run Tests

```bash
python -m unittest tests.py -v
```

## Main Classes

### Email
Stores sender, receiver, subject, body, timestamp, and read status.

### Inbox
Manages received emails, reading, deleting, searching, and unread counts.

### User
Allows users to send emails and manage their inbox.

## Learning Objectives

- Object-oriented programming
- Classes and objects
- Encapsulation
- Lists and collections
- Methods and object relationships
- Date and time handling
- Unit testing with unittest

## Author

Kura Lemma

## License

Educational project.
