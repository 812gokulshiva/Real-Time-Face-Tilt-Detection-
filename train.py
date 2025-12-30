import os
import time

# ------------------- DATA -------------------
trains = {
    101: {"name": "Chennai Express", "seats": 5},
    102: {"name": "Mumbai Express", "seats": 5},
    103: {"name": "Bangalore Express", "seats": 5},
}

bookings = []

# ------------------- UI FUNCTIONS -------------------
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def header():
    print("===============================================")
    print("        🚆 RAILWAY TICKET BOOKING SYSTEM        ")
    print("===============================================")

def loading(text="Processing"):
    for i in range(3):
        print(text + "." * (i + 1))
        time.sleep(0.4)
    print()

# ------------------- LOGIN SYSTEM -------------------
def login():
    clear()
    print("===============================================")
    print("               🔐 LOGIN PORTAL                 ")
    print("===============================================")

    username = "admin"
    password = "1234"
    attempts = 3

    while attempts > 0:
        user = input("Enter Username: ")
        pwd = input("Enter Password: ")

        if user == username and pwd == password:
            print("\n✔ Login Successful!")
            time.sleep(1)
            clear()
            return True
        else:
            attempts -= 1
            print(f"❌ Incorrect! Attempts left: {attempts}\n")

    print("❌ Too many failed attempts. Exiting...")
    exit()

# ------------------- MAIN FUNCTIONS -------------------
def show_trains():
    clear()
    header()
    print("------------ AVAILABLE TRAINS -------------")
    for no, d in trains.items():
        print(f" Train No : {no}")
        print(f" Train    : {d['name']}")
        print(f" Seats    : {d['seats']}")
        print("------------------------------------------")
    print()

def book_ticket():
    show_trains()
    train_no = input("Enter Train Number to Book: ")

    if not train_no.isdigit():
        print("\n❌ Please enter a valid train number!\n")
        return

    train_no = int(train_no)

    if train_no not in trains:
        print("\n❌ Invalid Train Number!\n")
        return

    if trains[train_no]["seats"] <= 0:
        print("\n❌ No Seats Available!\n")
        return

    name = input("Enter Passenger Name: ").strip()
    age = input("Enter Age: ").strip()

    if not name or not age.isdigit():
        print("\n❌ Invalid Passenger Details!\n")
        return

    loading("Booking Ticket")

    trains[train_no]["seats"] -= 1
    bookings.append({
        "name": name,
        "age": age,
        "train": trains[train_no]["name"]
    })

    print("✔ Ticket Booked Successfully!")
    print(f" Passenger : {name}")
    print(f" Train     : {trains[train_no]['name']}")
    print("------------------------------------------\n")

def view_bookings():
    clear()
    header()
    if not bookings:
        print("\n❌ No Tickets Booked Yet!\n")
    else:
        print("------------- BOOKED TICKETS --------------")
        for i, b in enumerate(bookings, start=1):
            print(f"{i}. {b['name']} | Age: {b['age']} | Train: {b['train']}")
        print("-------------------------------------------\n")

def cancel_ticket():
    view_bookings()
    if not bookings:
        return

    num = input("Enter Booking Number to Cancel: ")

    if not num.isdigit():
        print("\n❌ Invalid Input!\n")
        return

    num = int(num)

    if num < 1 or num > len(bookings):
        print("\n❌ Invalid Booking Number!\n")
        return

    cancelled = bookings.pop(num - 1)

    for d in trains.values():
        if d["name"] == cancelled["train"]:
            d["seats"] += 1

    loading("Cancelling Ticket")

    print("✔ Ticket Cancelled Successfully!")
    print(f" Passenger : {cancelled['name']}")
    print("------------------------------------------\n")

# ------------------- PROGRAM START -------------------
login()

while True:
    header()
    print("1️⃣  Show Available Trains")
    print("2️⃣  Book Ticket")
    print("3️⃣  View Booked Tickets")
    print("4️⃣  Cancel Ticket")
    print("5️⃣  Exit")
    print("===============================================")

    choice = input("Enter your choice: ")

    if choice == '1':
        show_trains()
    elif choice == '2':
        book_ticket()
    elif choice == '3':
        view_bookings()
    elif choice == '4':
        cancel_ticket()
    elif choice == '5':
        clear()
        print("Thanks for using Railway System! 👋")
        break
    else:
        print("\n❌ Invalid Choice! Try Again.\n")

    input("Press Enter to continue...")
    clear()