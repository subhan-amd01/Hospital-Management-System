import meeting
def staff_login(cnic):
    try:
        with open("staff.txt", "r") as f:
            data = f.read()
        records = data.split("---------------------")
        for record in records:
            if f"CNIC = {cnic}" in record:
                lines = record.strip().split("\n")
                name = age = role = salary = None
                for line in lines:
                    if line.startswith("Name"):
                        name = line.split("=")[1].strip()
                    elif line.startswith("Age"):
                        age = line.split("=")[1].strip()
                    elif line.startswith("Role"):
                        role = line.split("=")[1].strip()
                    elif line.startswith("Salary"):
                        salary = line.split("=")[1].strip()
                print("Staff matched!")
                print(f"Welcome {name}")
                while True:
                    print("\n1: Check meetings")
                    print("2: Search meeting")
                    print("3: Upcoming meetings")
                    print("4: Exit")
                    try:
                        op = int(input("Please select your option = "))
                        if op == 1:
                            meeting.today_meetings()
                        elif op == 2:
                            meeting.search_meeting()
                        elif op == 3:
                            meeting.upcoming_meetings()
                        elif op == 4:
                            print("Exiting...")
                            break
                        else:
                            print("Invalid option!")
                    except ValueError:
                        print("Please enter numbers only!")
                return
        print("Staff not found!")
    except FileNotFoundError:
        print("Staff file not found!")