import time
import customer
import manager
import abouthotel
import services
import forstaff

wc = "Welcome to Haven Hotel!!"
for s in wc:
    print(s, end="", flush=True)
    time.sleep(0.05)
print(f"\nPlease select from following:")
while True:
    print("1: About Hotel")
    print("2: About our services")
    print("3: Manager")
    print("4: Staff")
    print("5: For booking")
    print("6: Exit")
    try:
        select = int(input("Please select (1-6) = "))
    except ValueError:
        print("Please enter numbers only!")
        continue
    if select == 1:
        abouthotel.about_hotel()
    elif select == 2:
        services.services()
    elif select == 3:
        password = "manager123"
        passw = input("Enter password = ")
        if passw == password:
            manager.wellcome()
            while True:
                manager.service()
                back = input("Do you want to continue? (y/n) = ")
                if back.lower() != "y":
                    break
        else:
            print("Wrong password")
    elif select == 4:
        while True:
            try:
                cnic =input("Please enter your CNIC (13 digits) = ")
                if len(cnic) != 13:
                    print("CNIC must be exactly 13 digits!")
                else:
                    break
            except ValueError:
                print("Invalid input!")
                time.sleep(0.5)
        forstaff.staff_login(cnic)
    elif select == 5:
        name, age, cnic = customer.data()
        print("1: Standard Room")
        print("2: Deluxe Room")
        print("3: Luxury Room")
        print("4: Search by Booking ID")
        print("5: Search by CNIC")
        try:
            select_type = int(input("Please select (1-6) = "))
        except ValueError:
            print("Please enter numbers only!")
            continue
        if select_type == 1:
            st1 = customer.standard(name, age, cnic)
            room = st1.available_rooms()
            ci, co, bill = st1.stay_details()
            st1.record_data(room, ci, co, bill)
        elif select_type == 2:
            dt1 = customer.Deluxe(name, age, cnic)
            room = dt1.available_rooms()
            ci, co, bill = dt1.stay_details()
            dt1.record_data(room, ci, co, bill)
        elif select_type == 3:
            lt1 = customer.Luxuary(name, age, cnic)
            room = lt1.available_rooms()
            ci, co, bill = lt1.stay_details()
            lt1.record_data(room, ci, co, bill)
        elif select_type == 4:
            customer.search_booking()
        elif select_type == 5:
            customer.search_by_cnic()
        else:
            print("Invalid choice")
    elif select == 6:
        print("Thank you for using system!")
        break
    else:
        print("Invalid number!")