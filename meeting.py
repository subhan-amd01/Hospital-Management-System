from datetime import datetime
def create_meeting():
    title = input("Enter meeting title = ")
    date = input("Enter date (DD-MM-YYYY) = ")
    time = input("Enter time = ")

    if is_conflict(date, time):
        print("Already a meeting scheduled at this time!")
        return

    participants = input("Enter participants = ")

    with open("meetings.txt", "a") as f:
        f.write(f"""Title = {title}\nDate = {date}\nTime = {time}\nParticipants = {participants}\n---------------------\n""")
    print("Meeting scheduled!")
    
def view_meetings():
    try:
        with open("meetings.txt", "r") as f:
            data = f.read()
            records = data.split("---------------------")

            for record in records:
                if record.strip():
                    print("\n--- Meeting ---")
                    print(record)
    except FileNotFoundError:
        print("No meetings found!")
def search_meeting():
    search_title = input("Enter meeting title = ")

    with open("meetings.txt", "r") as f:
        data = f.read()
        records = data.split("---------------------")

        for record in records:
            if f"Title = {search_title}" in record:
                print(f"\nFound:")
                print(record)
                return

    print("Meeting not found")
def update_meeting():
    title_update = input("Enter meeting title to update = ")

    with open("meetings.txt", "r") as f:
        data = f.read()

    records = data.split("---------------------")

    updated_records = []
    found = False

    for record in records:

        if record.strip():

            if f"Title = {title_update}" in record:

                found = True

                new_title = input("Enter new title = ")
                new_date = input("Enter new date = ")
                new_time = input("Enter new time = ")
                new_participants = input("Enter participants = ")
                new_record = f"""Title = {new_title}\nDate = {new_date}\nTime = {new_time}\nParticipants = {new_participants}\n---------------------\n"""
                updated_records.append(new_record)
            else:
                updated_records.append(record)
    with open("meetings.txt", "w") as f:
        for record in updated_records:
            f.write(record.strip() + "\n")
    if found:
        print("Meeting updated successfully!")
    else:
        print("Meeting not found!")
def delete_meeting():
    title_delete = input("Enter meeting title = ")

    with open("meetings.txt", "r") as f:
        data = f.read()
        records = data.split("---------------------")

    updated = []
    found = False

    for record in records:
        if record.strip():
            if f"Title = {title_delete}" not in record:
                updated.append(record)
            else:
                found = True

    with open("meetings.txt", "w") as f:
        for record in updated:
            f.write(record.strip() + "\n---------------------\n")

    if found:
        print("Deleted successfully!")
    else:
        print("Meeting not found")
def is_conflict(date, time):
    try:
        with open("meetings.txt", "r") as f:
            data = f.read()
            records = data.split("---------------------")

            for record in records:
                if f"Date = {date}" in record and f"Time = {time}" in record:
                    return True
    except FileNotFoundError:
        return False
    return False
def upcoming_meetings():
    today = datetime.now().date()
    try:
        with open("meetings.txt", "r") as f:
            data = f.read()
            records = data.split("---------------------")
            found = False
            for record in records:
                if "Date =" in record:
                    date_str = record.split("Date = ")[1].split("\n")[0].strip()
                    meeting_date = datetime.strptime(date_str, "%d-%m-%Y").date()
                    if meeting_date >= today:
                        found = True
                        print("\nUpcoming Meeting:")
                        print(record)
            if not found:
                print("No upcoming meetings found!")
    except FileNotFoundError:
        print("Meetings file not found!")
def today_meetings():
    today = datetime.now().strftime("%d-%m-%Y")

    with open("meetings.txt", "r") as f:
        data = f.read()
        records = data.split("---------------------")

        for record in records:
            if f"Date = {today}" in record:
                print(f"\nToday's Meeting:")
                print(record)
    