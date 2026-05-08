import time
import staff
import meeting
import customer
def wellcome():
    name=input("Enter your name = ")
    wel="Hello manager ",name
    for s in wel:
        print(s,end="", flush=True)
        time.sleep(0.05)
    print()
def service():
    print("1: Add Staff")
    print("2: View Staff")
    print("3: Update Staff")
    print("4: Delete Staff")
    print("5: Search Staff")
    print("6: Create Meeting")
    print("7: View Meetings")
    print("8: Search Meeting")
    print("9: Update Meeting")
    print("10: Delete Meeting")
    print("11: Booking records")
    print("12: Exit")
    choice = input("Select option = ")
    if choice == "1":
        staff.add_staff()
    elif choice == "2":
        staff.view_staff()
    elif choice == "3":
        staff.update_staff()
    elif choice == "4":
        staff.delete_staff()
    elif choice == "5":
        staff.search_staff()
    elif choice == "6":
        meeting.create_meeting()
    elif choice == "7":
        meeting.view_meetings()
    elif choice == "8":
        meeting.search_meeting()
    elif choice == "9":
        meeting.update_meeting()
    elif choice == "10":
        meeting.delete_meeting()
    elif choice == "11":
        customer.view_bookings()
    elif choice == "12":
        print("Exiting from manager")
