import time
from datetime import datetime, timedelta
class standard:
    def __init__(self, name, age, cnic):
        self.name = name
        self.age = age
        self.cnic = cnic
    def show(self):
        print("Your name = ", self.name)
        print("Your age = ", self.age)
        print("Your CNIC = ", self.cnic)
    def available_rooms(self):
        print("Total rooms available in Standard type:")

        for i in range(1, 11):
            print(i, "Room")
        while True:
            try:
                select_rnum = int(input("Please select room number you want to book = "))
                if select_rnum < 1 or select_rnum > 10:
                    print("Invalid room number! Please select between 1 to 10.")
                elif is_room_booked("Standard", select_rnum):
                    print("This room is already booked! Please select another room.")
                else:
                    print("You selected room number =", select_rnum)
                    return select_rnum
            except ValueError:
                print("Please enter numbers only!")
    def stay_details(self):
        print(f"\nRoom Price Per Night = 5000 PKR")
        today = datetime.now()
        print("Today's Date =", today.strftime("%d-%m-%Y"))
        while True:
            try:
                days = int(input("How many days do you want to stay? = "))
                if days <= 0:
                    print("Please enter valid days!")
                else:
                    check_in = today.strftime("%d-%m-%Y")
                    check_out = (today + timedelta(days=days)).strftime("%d-%m-%Y")
                    bill = days * 5000
                    dis=(bill * 5) / 100
                    total_bill=bill-dis
                    print(f"\nCustomer Stay Details")
                    print("Name  = ", self.name)
                    print("Age  = ", self.age)
                    print("CNIC  = ", self.cnic)
                    print("Check-in Date  = ", check_in)
                    print("Check-out Date = ", check_out)
                    print("Total Days     = ", days)
                    print("Total Bill     = ", total_bill, "PKR")
                    break
            except ValueError:
                print("Invalid input! Please enter numbers only.")
        return check_in,check_out,total_bill
    def record_data(self, room_no, check_in, check_out, total_bill):
        booking_id = generate_booking_id()
        with open("booking.txt", "a") as f:
            f.write(f"""Booking Id = {booking_id}\nName = {self.name}\nAge = {self.age}\nCNIC = {self.cnic}\nRoom Type = Standard\nRoom No = {room_no}\nCheck-in = {check_in}\nCheck-out = {check_out}\nTotal Bill = {total_bill}\n---------------------\n""")
class Deluxe:
    def __init__(self, name, age, cnic):
        self.name = name
        self.age = age
        self.cnic = cnic
    def show(self):
        print("Your name = ", self.name)
        print("Your age = ", self.age)
        print("Your CNIC = ", self.cnic)
    def available_rooms(self):
        print("Total rooms available in Deluxe type:")
        for i in range(1, 11):
            print(i, "Room")
        while True:
            try:
                select_rnum = int(input("Please select room number you want to book = "))
                if select_rnum < 1 or select_rnum > 10:
                    print("Invalid room number! Please select between 1 to 10.")
                elif is_room_booked("Deluxe", select_rnum):
                    print("This room is already booked! Please select another room.")
                else:
                    print("You selected room number =", select_rnum)
                    return select_rnum
            except ValueError:
                print("Please enter numbers only!")
    def stay_details(self):
        print(f"\n Room Price Per Night = 10000 PKR")
        today = datetime.now()
        print("Today's Date =", today.strftime("%d-%m-%Y"))
        while True:
            try:
                days = int(input("How many days do you want to stay? = "))
                if days <= 0:
                    print("Please enter valid days!")
                else:
                    check_in = today.strftime("%d-%m-%Y")
                    check_out = (today + timedelta(days=days)).strftime("%d-%m-%Y")
                    bill = days * 10000
                    dis=(bill * 5) / 100
                    total_bill=bill-dis
                    print(f"\nCustomer Stay Details")
                    print("Name  = ", self.name)
                    print("Age  = ", self.age)
                    print("CNIC  = ", self.cnic)
                    print("Check-in Date  = ", check_in)
                    print("Check-out Date = ", check_out)
                    print("Total Days     = ", days)
                    print("Total Bill     = ", total_bill, "PKR")
                    break
            except ValueError:
                print("Invalid input! Please enter numbers only.")
        return check_in,check_out,total_bill
    def record_data(self, room_no, check_in, check_out, total_bill):
        booking_id = generate_booking_id()
        with open("booking.txt", "a") as f:
            f.write(f"""Booking Id = {booking_id}\nName = {self.name}\nAge = {self.age}\nCNIC = {self.cnic}\nRoom Type = Deluxe\nRoom No = {room_no}\nCheck-in = {check_in}\nCheck-out = {check_out}\nTotal Bill = {total_bill}\n---------------------\n""")
class Luxuary:
    def __init__(self, name, age, cnic):
        self.name = name
        self.age = age
        self.cnic = cnic
    def show(self):
        print("Your name = ", self.name)
        print("Your age = ", self.age)
        print("Your CNIC = ", self.cnic)
    def available_rooms(self):
        print("Total rooms available in Luxuary type:")
        for i in range(1, 11):
            print(i, "Room")
        while True:
            try:
                select_rnum = int(input("Please select room number you want to book = "))
                if select_rnum < 1 or select_rnum > 10:
                    print("Invalid room number! Please select between 1 to 10.")
                elif is_room_booked("Luxuary", select_rnum):
                    print("This room is already booked! Please select another room.")
                else:
                    print("You selected room number =", select_rnum)
                    return select_rnum
            except ValueError:
                print("Please enter numbers only!")
    def stay_details(self):
        print(f"\nRoom Price Per Night = 15000 PKR")
        today = datetime.now()
        print("Today's Date =", today.strftime("%d-%m-%Y"))
        while True:
            try:
                days = int(input("How many days do you want to stay? = "))
                if days <= 0:
                    print("Please enter valid days!")
                else:
                    check_in = today.strftime("%d-%m-%Y")
                    check_out = (today + timedelta(days=days)).strftime("%d-%m-%Y")
                    bill = days * 15000
                    dis=(bill * 5) / 100
                    total_bill=bill-dis
                    print(f"\nCustomer Stay Details")
                    print("Name  = ", self.name)
                    print("Age  = ", self.age)
                    print("CNIC  = ", self.cnic)
                    print("Check-in Date  = ", check_in)
                    print("Check-out Date = ", check_out)
                    print("Total Days     = ", days)
                    print("Total Bill     = ", total_bill, "PKR")
                    break
            except ValueError:
                print("Invalid input! Please enter numbers only.")
        return check_in,check_out,total_bill
    def record_data(self, room_no, check_in, check_out, total_bill):
        booking_id = generate_booking_id()
        with open("booking.txt", "a") as f:
            f.write(f"""Booking Id = {booking_id}\nName = {self.name}\nAge = {self.age}\nCNIC = {self.cnic}\nRoom Type = Luxuary\nRoom No = {room_no}\nCheck-in = {check_in}\nCheck-out = {check_out}\nTotal Bill = {total_bill}\n---------------------\n""")
def data():
    name = input("Please enter your name = ")
    while True:
        try:
            age = int(input("Please enter your age = "))
            if age<17:
                print("you ae must be greater than 18")
            else:
                print("you are eligible")
                break
        except ValueError:
            print("Invalid input!")
            time.sleep(0.5)
    while True:
        try:
            cnic = int(input("Please enter your CNIC (13 digits) = "))
            if len(str(cnic)) != 13:
                print("CNIC must be exactly 13 digits!")
            else:
                break
        except ValueError:
            print("Invalid input!")
            time.sleep(0.5)
    return name, age, cnic
def generate_booking_id():
    try:
        with open("booking.txt", "r") as f:
            data = f.read()
            return data.count("Booking Id") + 1
    except FileNotFoundError:
        return 1
def is_room_booked(room_type, room_no):
    try:
        with open("booking.txt", "r") as f:
            data = f.read()
            records = data.split("---------------------")
            for record in records:
                if f"Room Type = {room_type}" in record and f"Room No = {room_no}" in record:
                    return True
        return False
    except FileNotFoundError:
        return False
def view_bookings():
    try:
        with open("booking.txt", "r") as f:
            data = f.read()
            records = data.split("---------------------")
            for record in records:
                if record.strip() != "":
                    print(f"\nBooking Record")
                    print(record)
    except FileNotFoundError:
        print("No bookings found!")
def search_booking():
    search_id = input("Enter Booking ID = ")
    with open("booking.txt", "r") as f:
        data = f.read()
        records = data.split("---------------------")

        for record in records:
            if f"Booking Id = {search_id}" in record:
                print(f"Booking Found")
                print(record)
                return
    print("Booking not found")
def search_by_cnic():
    search_cnic = input("Enter CNIC = ")
    with open("booking.txt", "r") as f:
        data = f.read()
        records = data.split("---------------------")

        for record in records:
            if f"CNIC = {search_cnic}" in record:
                print(f"\nBooking Found")
                print(record)
                return
    print("Booking not found")