# Heaven Hotel Management System

A terminal-based Hotel Management System built in Python for **Heaven Hotel** — a modern hospitality destination located on Khayaban-e-Jinnah, DHA Lahore.

---

## About

This project simulates real-world hotel operations through a modular command-line interface, covering everything from customer room bookings to internal staff and meeting management.

---

## Features

### Customer Booking
- Book Standard (5,000 PKR/night), Deluxe (10,000 PKR/night), or Luxury (15,000 PKR/night) rooms
- 10 rooms per category with real-time availability checking
- Automatic 5% discount applied to every booking
- Auto-generated Booking IDs with check-in/check-out date calculation
- Search bookings by Booking ID or CNIC
- All records saved persistently to `booking.txt`

### Manager Portal *(password protected)*
- Full staff CRUD — add, view, update, delete, and search staff records
- Meeting management — create, view, search, update, and delete meetings
- Conflict detection prevents double-booking of meeting slots
- View all customer booking records

### Staff Portal *(CNIC-based login)*
- View today's meetings
- Search meetings by title
- View upcoming meetings

### Hotel Information
- Animated typewriter-style display of hotel info, services, and room details

---

## Tech Stack

- **Language:** Python 3
- **Storage:** File I/O (txt-based persistent storage)
- **Concepts:** OOP, datetime, Modular architecture
- **Libraries:** Standard library only (no installation required)

---

## Project Structure

```
Heaven-Hotel-Management-System/
│
├── main.py          # Entry point — main menu
├── customer.py      # Room booking classes and functions
├── manager.py       # Manager dashboard
├── staff.py         # Staff CRUD operations
├── meeting.py       # Meeting scheduling and management
├── forstaff.py      # Staff login portal
├── services.py      # Hotel services display
└── abouthotel.py    # Hotel information display
```

---

## How to Run

```bash
python main.py
```

> No external libraries required — uses Python standard library only.

---

## Default Login Credentials

| Role    | Credential       |
|---------|-----------------|
| Manager | Password: `manager123` |
| Staff   | Your 13-digit CNIC |

---

## License

This project is licensed under the MIT License.
