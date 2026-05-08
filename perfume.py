perfumes = [
    {"id": 1, "name": "J. Exclusive", "brand": "J.", "price": 2500},
    {"id": 2, "name": "J. Janan", "brand": "J.", "price": 3000},
    {"id": 3, "name": "J. Wasim Akram 502", "brand": "J.", "price": 2800},
    {"id": 4, "name": "J. Intenso", "brand": "J.", "price": 3200},
    {"id": 5, "name": "J. Gold Edition", "brand": "J.", "price": 3500},

    {"id": 6, "name": "WB Oud", "brand": "WB by Hemani", "price": 2000},
    {"id": 7, "name": "WB Musk", "brand": "WB by Hemani", "price": 1800},
    {"id": 8, "name": "WB Amber", "brand": "WB by Hemani", "price": 2200},
    {"id": 9, "name": "WB Rose", "brand": "WB by Hemani", "price": 1700},
    {"id": 10, "name": "WB Sandal", "brand": "WB by Hemani", "price": 1900},

    {"id": 11, "name": "Wasim Akram 414", "brand": "Wasim Akram", "price": 3000},
    {"id": 12, "name": "Wasim Akram 777", "brand": "Wasim Akram", "price": 3500},
    {"id": 13, "name": "Wasim Akram Legend", "brand": "Wasim Akram", "price": 3300},
    {"id": 14, "name": "Wasim Akram Classic", "brand": "Wasim Akram", "price": 2800},
    {"id": 15, "name": "Wasim Akram Fresh", "brand": "Wasim Akram", "price": 2600}
]
def login():
    print("1. Customer")
    print("2. Manager")

    choice = input("Select role: ")

    if choice == "1":
        username = input("Enter username: ")
        print("Login successful as Customer")
        return "customer"

    elif choice == "2":
        username = input("Enter username: ")
        password = input("Enter password: ")
        manager_menu()
        if len(password) < 8:
            print("Password must be at least 8 characters long!")
            return None

        if username == "admin" and password == "admin1234":
            print("Login successful as Manager")
            return "manager"
        else:
            print("Invalid manager credentials")
            return None

    else:
        print("Invalid role selection")
        return None

def show_perfumes():
    print("\n--- All Perfumes ---")
    for p in perfumes:
        print(f"ID: {p['id']} | {p['name']} | Brand: {p['brand']} | Price: {p['price']}")


def add_perfume():
    new_id = len(perfumes) + 1
    name = input("Enter perfume name: ")
    brand = input("Enter brand name: ")
    price = int(input("Enter price: "))

    perfumes.append({
        "id": new_id,
        "name": name,
        "brand": brand,
        "price": price
    })

    print("Perfume added successfully!")


def update_price():
    pid = int(input("Enter perfume ID to update price: "))

    for p in perfumes:
        if p["id"] == pid:
            new_price = int(input("Enter new price: "))
            p["price"] = new_price
            print("Price updated successfully!")
            return

    print("Perfume not found!")


def delete_perfume():
    pid = int(input("Enter perfume ID to delete: "))

    for p in perfumes:
        if p["id"] == pid:
            perfumes.remove(p)
            print("Perfume deleted successfully!")
            return

    print("Perfume not found!")


def manager_menu():
    while True:
        print("\n--- Manager Menu ---")
        print("1. View Perfumes")
        print("2. Add Perfume")
        print("3. Update Price")
        print("4. Delete Perfume")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_perfumes()
        elif choice == "2":
            add_perfume()
        elif choice == "3":
            update_price()
        elif choice == "4":
            delete_perfume()
        elif choice == "5":
            print("Exiting Manager Menu")
            break
        else:
            print("Invalid choice!")
    
role = login()

if role == "customer":
    print("Welcome Customer Menu")
elif role == "manager":
    print("Welcome Manager Menu")
else:
    print("Program Ended")