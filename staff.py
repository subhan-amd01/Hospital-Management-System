import time
def add_staff():
    name = input("Enter staff name = ")
    age=int(input(f"Enter the age of {name} = "))
    while True:
        cnic = input(f"Enter the CNIC number for {name} = ")
        if not cnic.isdigit():
            print("CNIC must contain numbers only!")
        elif len(cnic) != 13:
            print("CNIC must be exactly 13 digits!")
        else:
            break
    role = input(f"Enter role like (Manager/Receptionist/Cleaner) for {name} = ")
    salary = input(f"Enter salary for {name} = ")
    with open("staff.txt", "a") as f:
            f.write(f"""Name = {name}\nAge = {age}\nCNIC = {cnic}\nRole = {role}\nSalary = {salary}\n---------------------\n""")
    successful="Staff added successfully!"
    for s in successful:
        print(s,end="", flush=True)
        time.sleep(0.05)
    print()
def view_staff():
    try:
        with open("staff.txt", "r") as f:
            data = f.read()
            records = data.split("---------------------")
            for record in records:
                if record.strip() != "":
                    print("\n--- Staff Record ---")
                    print(record)
    except FileNotFoundError:
        print("No staff data found!")
def update_staff():
    cnic_to_update = input("Enter CNIC: ")
    with open("staff.txt", "r") as f:
        data = f.read()
        records = data.split("---------------------")
    updated_records = []
    found = False
    for record in records:
        if record.strip() != "":
            if f"CNIC = {cnic_to_update}" in record:
                found = True
                name = input("Enter new name: ")
                age = input("Enter new age: ")
                role = input("Enter new role: ")
                salary = input("Enter new salary: ")

                new_record = f"""Name = {name}\nAge = {age}\nRole = {role}\nSalary = {salary}\n---------------------\n"""
                updated_records.append(new_record)
            else:
                updated_records.append(record)
    with open("staff.txt", "w") as f:
        for record in updated_records:
            f.write(record.strip() + "\n---------------------\n")
    if found:
        print("Staff updated successfully!")
    else:
        print("Staff not found")
def delete_staff():
    cnic_to_delete = input("Enter CNIC: ")
    with open("staff.txt", "r") as f:
        data = f.read()
        records = data.split("---------------------")
    updated_records = []
    found = False
    for record in records:
        if record.strip() != "":
            if f"CNIC = {cnic_to_delete}" not in record:
                updated_records.append(record)
            else:
                found = True
    with open("staff.txt", "w") as f:
        for record in updated_records:
            f.write(record.strip() + "\n---------------------\n")
    if found:
        print("Staff deleted successfully!")
    else:
        print("Staff not found")
def search_staff():
    name_to_search = input("Enter name: ")
    with open("staff.txt", "r") as f:
        data = f.read()
        records = data.split("---------------------")
        for record in records:
            if f"Name = {name_to_search}" in record:
                print(f"\nFound:")
                print(record)
                return
    print("Staff not found")