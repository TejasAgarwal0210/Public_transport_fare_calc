import sys
import random
import json
import os
from datetime import datetime
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QStackedWidget
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap

# USER LOGIN AND REGISTRATION SYSTEM

user_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.json")

# Loading existing accounts
if os.path.exists(user_file):
    with open(user_file, "r") as file:
        users = json.load(file)
else:
    users = {}

while True:

    print("\n========== RTC USER PORTAL ==========")
    print("1. Login")
    print("2. Create Account")
    print("=====================================")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\n---------- LOGIN ----------")

        name = input("Enter your name: ")
        phone = input("Enter your phone number: ")

        if phone in users and users[phone].lower() == name.lower():
            print(f"\nWelcome back, {name}!")
            break

        else:
            print("\nAccount not found. Please create an account first.")

    elif choice == "2":

        print("\n---------- CREATE ACCOUNT ----------")

        #name
        while True:
            name=input("Enter your name (not more than 20char): ")
            if len(name.replace(" ", "")) > 20:
                print("invalid input -- pls enter <= 20 char")
            elif not name.replace(" ", "").isalpha():
                print("invalid input -- pls enter only alphabets")
            else:
                break

        #phno
        while True: 
            try:          
                phone = int(input("Enter your ph no: "))
                if len(str(phone)) != 10:
                    print("INVALID PHNO -- pls enter 10 digit phno")
                else:
                    break
            except ValueError:
                print("Invalid input. Please enter a valid phone number.")

#checking if the phone number already exists in the users dictionary
        if str(phone) in users:
            print("An account with this phone number already exists.")

        else:
            users[str(phone)] = name

            with open(user_file, "w") as file:
                json.dump(users, file, indent=4)

            print(f"\nAccount created successfully! Welcome, {name.upper()}.")
            break

    else:
        print("Invalid choice. Please try again.")

print("===================================================")

#describing routes
bus_routes = {
    "410-FA": {
        "route": "Jalahalli Cross to Banashankari",
        "stops": {
            1: "Jalahalli Cross",
            2: "Systems Peenya",
            3: "TVS Cross Peenya",
            4: "Rolling Mill",
            5: "NTTF Peenya",
            6: "Brundavana Peenya",
            7: "Peenya 14th Cross",
            8: "Rajagopalanagara",
            9: "Peenya 2nd Stage",
            10: "Hegganahalli",
            11: "Sunkadakatte",
            12: "Kottigepalya",
            13: "Summanahalli",
            14: "Kamakshipalya",
            15: "Vijayanagara",
            16: "Nayandahalli",
            17: "PES College",
            18: "Hoskerehalli",
            19: "Kathriguppe",
            20: "Kadirenahalli Cross",
            21: "Banashankari"
        }
    },

    "248": {
        "route": "Jalahalli Cross to KR Market",
        "stops": {
            1: "Jalahalli Cross",
            2: "Systems Peenya",
            3: "TVS Cross Peenya",
            4: "Rolling Mill",
            5: "NTTF Peenya",
            6: "Brundavana Peenya",
            7: "Peenya 14th Cross",
            8: "Rajagopalanagara",
            9: "Peenya 2nd Stage",
            10: "Milk Dairy Hegganahalli",
            11: "Hegganahalli",
            12: "Hegganahalli Cross",
            13: "Neelagiri Thopu",
            14: "Vigneshwara Nagara",
            15: "Janapriya Apartment",
            16: "Sunkadakatte",
            17: "Kottigepalya",
            18: "Summanahalli",
            19: "Kamakshipalya",
            20: "KHB Colony",
            21: "Raheja Apartment",
            22: "Agrahara Dasarahalli",
            23: "Vijayanagara Vijaya Bank",
            24: "Vijayanagara",
            25: "Maruthi Mandira",
            26: "Vijayanagara Bus Station",
            27: "Attiguppe",
            28: "Deepanjalinagara",
            29: "Bapujinagara",
            30: "New Guddadahalli",
            31: "Mysore Road Tollgate",
            32: "Sirsi Circle",
            33: "Vinayaka Talkies",
            34: "Rayan Circle",
            35: "KR Market"
        }
    },

    "242": {
        "route": "KR Market to Tavarekere",
        "stops": {
            1: "KR Market",
            2: "Rayan Circle",
            3: "Water Tank Chamarajapet",
            4: "Chamarajapet",
            5: "Sirsi Circle",
            6: "Binnypet",
            7: "Binny Mill",
            8: "Hunasemara",
            9: "Magadi Road 5th Cross",
            10: "Magadi Road 10th Cross",
            11: "Magadi Road Metro Station",
            12: "Prasanna Theatre",
            13: "Magadi Road Tollgate",
            14: "Agrahara Dasarahalli",
            15: "KHB Colony",
            16: "Kamakshipalya",
            17: "Summanahalli",
            18: "Kottigepalya",
            19: "Lakshmi Institution",
            20: "Sunkadakatte",
            21: "Janapriya Apartment",
            22: "Herohalli Cross",
            23: "Anjananagara",
            24: "East West College Cross",
            25: "Byadarahalli",
            26: "Byadarahalli College Cross",
            27: "Gollarahatti",
            28: "Kachohalli Gate",
            29: "Chikka Gollarahatti",
            30: "Forest Gate",
            31: "Machohalli Gate",
            32: "Kadabagere Cross",
            33: "Seegehalli Gate",
            34: "Hamsa Farm",
            35: "Channenahalli Arch",
            36: "Channenahalli",
            37: "Honaganahatti",
            38: "Channadasipalya",
            39: "Lakkuppe",
            40: "Ganesha Temple Tavarekere",
            41: "Tavarekere"
        }
    },

    "410-K": {
        "route": "Jalahalli Cross to Banashankari",
        "stops": {
            1: "Jalahalli Cross",
            2: "Systems Peenya",
            3: "TVS Cross Peenya",
            4: "Rolling Mill",
            5: "NTTF Peenya",
            6: "Brundavana Peenya",
            7: "Peenya 14th Cross",
            8: "Rajagopalanagara",
            9: "Peenya 2nd Stage",
            10: "Hegganahalli",
            11: "Sunkadakatte",
            12: "Kottigepalya",
            13: "Summanahalli",
            14: "Nagarabhavi Circle",
            15: "Nayandahalli",
            16: "PES College",
            17: "Hoskerehalli",
            18: "Kathriguppe",
            19: "Kamakya Talkies",
            20: "Kadirenahalli Cross",
            21: "Banashankari Bus Station"
        }
    },

    "410-FG": {
        "route": "Banashankari to Chikkabanavara",
        "stops": {
            1: "Banashankari Bus Station",
            2: "Kadirenahalli Cross",
            3: "Kathriguppe",
            4: "Hoskerehalli Junction",
            5: "PES College",
            6: "Nayandahalli",
            7: "Nagarabhavi Circle",
            8: "Summanahalli",
            9: "Kottigepalya",
            10: "Sunkadakatte",
            11: "Laggere Bridge",
            12: "Peenya",
            13: "Jalahalli Cross",
            14: "T Dasarahalli",
            15: "8th Mile",
            16: "Bagalagunte",
            17: "Sapthagiri College",
            18: "Chikkabanavara Railway Station",
            19: "Chikkabanavara"
        }
    },

    "248-G": {
        "route": "Jalahalli Cross to Nelamangala",
        "stops": {
            1: "Jalahalli Cross",
            2: "Systems Peenya",
            3: "TVS Cross Peenya",
            4: "Rolling Mill",
            5: "NTTF Peenya",
            6: "Peenya 2nd Stage",
            7: "T Dasarahalli",
            8: "8th Mile",
            9: "Bagalagunte",
            10: "Chikkabanavara",
            11: "Nelamangala Bus Station"
        }
    },

    "401-AN": {
        "route": "Yelahanka Old Town to Nelamangala",
        "stops": {
            1: "Yelahanka Old Town",
            2: "Yelahanka Satellite Town",
            3: "NES Office",
            4: "Chikka Bommasandra",
            5: "Jalahalli Cross",
            6: "T Dasarahalli",
            7: "8th Mile",
            8: "Bagalagunte",
            9: "Nelamangala Bus Station"
        }
    },

    "410": {
        "route": "Bommanahalli to Jalahalli Cross",
        "stops": {
            1: "Bommanahalli",
            2: "Rupena Agrahara",
            3: "Central Silk Board",
            4: "BTM Layout",
            5: "MICO Layout",
            6: "Jayadeva Hospital",
            7: "Ragigudda Temple",
            8: "Jayanagara 5th Block",
            9: "Sangam Circle",
            10: "Banashankari Bus Station",
            11: "Kadirenahalli Cross",
            12: "Kathriguppe",
            13: "PES College",
            14: "Nayandahalli",
            15: "Vijayanagara",
            16: "Agrahara Dasarahalli",
            17: "KHB Colony",
            18: "Kamakshipalya",
            19: "Summanahalli",
            20: "Kottigepalya",
            21: "Sunkadakatte",
            22: "Janapriya Apartment",
            23: "Vigneshwara Nagara",
            24: "Neelagiri Thopu",
            25: "Hegganahalli Cross",
            26: "Hegganahalli",
            27: "Peenya 2nd Stage",
            28: "Peenya 14th Cross",
            29: "Brundavana Peenya",
            30: "NTTF Peenya",
            31: "Rolling Mill",
            32: "TVS Cross Peenya",
            33: "Systems Peenya",
            34: "Jalahalli Cross"
        }
    }
}

#to print bus no and their routes
for busno, details in bus_routes.items():
    print(f"Bus No: {busno}:", f"{details["route"]}")

print("===================================================")

#choosing bus no and printing stops
while True:
    bus_no = input("Enter the bus number (or type 'q' to quit):")
    if bus_no.lower() == "q":
        print("Exiting the program. Goodbye!")
        sys.exit()
    elif bus_no in bus_routes:
        print()
        print("---------------------------------------------------")
        print()
        print(f"Route for bus no {bus_no} {bus_routes[bus_no]['route']}:")
        print()
        print("---------------------------------------------------")
        for stop_no, stop_name in bus_routes[bus_no]['stops'].items():
            print(f"{stop_no}: {stop_name}")
        break
    elif bus_no not in bus_routes:
        print("Invalid bus number. Please try again.")

print("===================================================")

#boarding stop selection and confirmation
while True:
    while True:
        try:
            stop_no1 = int(input("Enter the stop no. from where u will board: "))
            if stop_no1 in bus_routes[bus_no]["stops"]:
                print(f"You will board at {bus_routes[bus_no]['stops'][stop_no1]}")
                break
            else:
                print("Invalid stop number. Please try again.")    

        except ValueError:
            print("Invalid input. Please enter a valid integer for the stop number.")
            continue

    confi = input("Are you sure about the stop no. from where u will board? (y/n): ")
    if confi.lower() == "y":
        print("====================================================")
        print("BOARD LOCATION: ", bus_routes[bus_no]['stops'][stop_no1])
        print("====================================================")
        break
    elif confi.lower() == "n":
        print("Please re-enter the stop no. from where u will board.")
        continue
    else:
        print("Invalid input. Please enter 'y' or 'n'.")
        continue

#destination stop selection and confirmation
while True:
    while True:    
        try:
            stop_no2 = int(input("Enter the stop no. where u will get down: "))
            if stop_no2 == stop_no1:
                print("You cannot get down at the same stop where you boarded. Please enter a different stop number.")
            elif stop_no2 in bus_routes[bus_no]["stops"]:
                print(f"You will get down at {bus_routes[bus_no]['stops'][stop_no2]}")
                break
            else:
                print("Invalid stop number. Please try again.")
                 
        except ValueError:
            print("Invalid input. Please enter a valid integer for the stop number.")
            continue

    confi = input("Are you sure about the stop no. where u will get down? (y/n): ")
    if confi.lower() == "y":
        print("====================================================")
        print("DESTINATION LOCATION: ", bus_routes[bus_no]['stops'][stop_no2])
        print("====================================================")
        break
    elif confi.lower() == "n":
        print("Please re-enter the stop no. where u want to get down.")
        continue
    else:
        print("Invalid input. Please enter 'y' or 'n'.")
        continue

#displaying boarding and destination stops
print(f"Your boarding stop is: {bus_routes[bus_no]['stops'][stop_no1]}")
print(f"Your destination stop is: {bus_routes[bus_no]['stops'][stop_no2]}")
print("===================================================")

#fare calculation
if stop_no1 < stop_no2:
    diff = stop_no2 - stop_no1
    if diff <= 4:
        fare = 6
    elif diff <= 8:
        fare = 12
    elif diff <= 12:
        fare = 18
    elif diff <= 16:
        fare = 24
    else:
        fare = 30
else:
    diff = stop_no1 - stop_no2
    if diff <= 4:
        fare = 6
    elif diff <= 8:
        fare = 12
    elif diff <= 12:
        fare = 18
    elif diff <= 16:
        fare = 24
    else:
        fare = 30

print(f"Your fare for the journey from {bus_routes[bus_no]['stops'][stop_no1]} to {bus_routes[bus_no]['stops'][stop_no2]} is: Rs. {fare}")

#counting no of tickets
while True:
    try:
        print("---------------------------------------------------")
        print("Booking more than 1 ticket? (No discount applicable for multiple tickets)")
        count = int(input("Enter the number of tickets you want to book: "))
        print("---------------------------------------------------")
        if count > 0:
            break
        else:
            print("Invalid input. Please enter a positive integer for the number of tickets.")
    except ValueError:
        print("Invalid input. Please enter a valid integer for the number of tickets.")

#bookingid generation
booking_ID = []
while True:
    bookingid = random.randint(1000000, 9999999)
    if bookingid not in booking_ID:
        booking_ID.append(bookingid)
        break
    else:
        continue

#discounts
if count == 1:
    while True:
        discinp = input("Do you want to opt for discount(Student/Senior Citizen)? (y/n): ")
        if discinp.lower() == "y":
            print("============================================================")
            print("Available discounts:")
            print("1. Minor Discount (20% off)(Applicable for age below 18)")
            print("2. Senior Citizen Discount (15% off)(Applicable for age 60 and above)")
            print("============================================================")
            while True:
                try:
                    agecrit = int(input("Enter your ---Age--- in number: "))
                    if agecrit < 18:
                        fare *= 0.8  # Apply 20% discount
                        print("Minor discount applied. New fare: Rs.", fare)
                        break
                    elif agecrit >= 60:
                        fare *= 0.85  # Apply 15% discount
                        print("Senior citizen discount applied. New fare: Rs.", fare)
                        break
                    else:
                        print("you are not eligible for any discount. Fare remains: Rs.", fare)
                        break
                except ValueError:
                    print("Invalid input. Please enter a valid integer for age.")
                    continue
            break
        elif discinp.lower() == "n":
            print("No discount applied. Fare remains: Rs.", fare)
            break
        else:
            print("Invalid input. Please enter 'y' or 'n'")
else:
    print("No discount applicable for multiple tickets. Fare remains: Rs.", fare)

#totalfare calculation
total_fare = count * fare
print("===================================================")
print(f"Total fare for {count} tickets is: Rs. {total_fare}")
print("===================================================")

#payment method selection
while True:
    payment_method = input("Enter the payment method (1 : cash / 2 : online): ")

    if payment_method == "1":
        payment_choice = 1
        print("===========================================================")
        print("Generating the digital receipt for cash payment...")
        print("===========================================================")
        break

    elif payment_method == "2":
        payment_choice = 2
        print("===========================================================")
        print("Please complete the online payment by scanning the QR code.")
        print("===========================================================")
        break

    else:
        print("Invalid payment method. Please try again.")

#datetime generation
now = datetime.now()
time_rn = now.strftime("%H:%M:%S")    
date_rn = now.strftime("%d/%m/%Y")

#PYQT5 GUI FOR PAYMENT AND RECEIPT
class PaymentWindow(QWidget):
    def __init__(self, payment_choice):
        super().__init__()

        self.payment_choice = payment_choice

        self.setWindowTitle("Bus Ticket Receipt")
        self.setGeometry(450, 150, 450, 550)

        self.pages = QStackedWidget(self)

        self.payment_page = QWidget()
        self.receipt_page = QWidget()

        self.pages.addWidget(self.payment_page)
        self.pages.addWidget(self.receipt_page)

        self.paymentUI()
        self.receiptUI()

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.pages)
        self.setLayout(main_layout)

        if self.payment_choice == 1:
            self.save_booking_info()
            self.pages.setCurrentWidget(self.receipt_page)
        else:
            self.pages.setCurrentWidget(self.payment_page)

    # ---------------- PAYMENT PAGE ----------------

    def paymentUI(self):

        self.button1 = QPushButton("Print Receipt")
        self.label1 = QLabel("Scan the QR code to \ncomplete the payment.")
        self.label2 = QLabel()
        self.label3 = QLabel(f"Total Fare: ₹{total_fare}")

        vbox = QVBoxLayout()

        vbox.addWidget(self.label1)
        vbox.addWidget(self.label2)
        vbox.addWidget(self.label3)
        vbox.addWidget(self.button1)

        vbox.setAlignment(self.label1, Qt.AlignCenter)
        vbox.setAlignment(self.label2, Qt.AlignCenter)
        vbox.setAlignment(self.label3, Qt.AlignCenter)
        vbox.setAlignment(self.button1, Qt.AlignCenter)

        self.payment_page.setLayout(vbox)

        self.label1.setAlignment(Qt.AlignCenter)

        self.label2.setPixmap(
            QPixmap("qr_code.jpg").scaled(
                250, 250,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        self.label1.setStyleSheet(
            "font-size: 24px;"
            "font-weight: bold;"
        )

        self.label3.setStyleSheet(
            "font-size: 35px;"
            "font-weight: bold;"
        )

        self.button1.setStyleSheet("font-size: 28px;")

        self.button1.clicked.connect(self.show_receipt)

    # ---------------- RECEIPT PAGE ----------------

    def receiptUI(self):

        if self.payment_choice == 1:
            self.label4 = QLabel("BOOKING CONFIRMED")
            self.label12 = QLabel("TO BE PAID TO CONDUCTOR")

        else:
            self.label4 = QLabel("PAYMENT SUCCESSFUL")
            self.label12 = QLabel("✓ PAID ONLINE")

        self.label5 = QLabel(f"RTC {bus_no}")
        self.label6 = QLabel(f"Date:{date_rn}        Time:{time_rn}")
        self.label7 = QLabel(f"{bus_routes[bus_no]['stops'][stop_no1]}")
        self.label8 = QLabel("TO")
        self.label9 = QLabel(f"{bus_routes[bus_no]['stops'][stop_no2]}")
        self.label13 = QLabel(f"Booking ID: {bookingid}")
        self.label10 = QLabel(f"No. of tickets: {count}")
        self.label11 = QLabel(f"Total Fare: Rs. ₹{total_fare}")

        vbox2 = QVBoxLayout()

        vbox2.addWidget(self.label4)
        vbox2.addWidget(self.label5)
        vbox2.addWidget(self.label6)
        vbox2.addWidget(self.label7)
        vbox2.addWidget(self.label8)
        vbox2.addWidget(self.label9)
        vbox2.addWidget(self.label13)
        vbox2.addWidget(self.label10)
        vbox2.addWidget(self.label11)
        vbox2.addWidget(self.label12)

        for label in [
            self.label4, self.label5, self.label6,
            self.label7, self.label8, self.label9,
            self.label13, self.label10, self.label11,
            self.label12
        ]:
            vbox2.setAlignment(label, Qt.AlignCenter)

        self.receipt_page.setLayout(vbox2)

        self.label4.setObjectName("success")
        self.label5.setObjectName("heading")
        self.label6.setObjectName("date")
        self.label13.setObjectName("booking")
        self.label7.setObjectName("route")
        self.label8.setObjectName("arrow")
        self.label9.setObjectName("route")
        self.label10.setObjectName("tickets")
        self.label11.setObjectName("fare")
        self.label12.setObjectName("paid")

        self.receipt_page.setStyleSheet("""

            QWidget {
                background-color: #FFFDF8;
            }

            QLabel {
                color: #292929;
                font-family: 'Segoe UI';
                font-size: 17px;
            }

            QLabel#success {
                background-color: #E8F5E9;
                color: #238044;
                font-size: 16px;
                font-weight: bold;
                padding: 10px;
                border-radius: 8px;
            }

            QLabel#heading {
                font-size: 27px;
                font-weight: bold;
                color: #252525;
                padding: 12px;
            }

            QLabel#booking {
                font-size: 14px;
                font-weight: bold;
                color: #777777;
                padding: 5px;
            }

            QLabel#date {
                font-size: 13px;
                color: #777777;
                padding: 5px;
            }

            QLabel#route {
                color: #D94F70;
                font-size: 19px;
                font-weight: bold;
                padding: 8px;
            }

            QLabel#arrow {
                color: #D94F70;
                font-size: 23px;
                font-weight: bold;
            }

            QLabel#tickets {
                font-size: 16px;
                font-weight: bold;
                color: #555555;
                padding: 8px;
            }

            QLabel#fare {
                font-size: 38px;
                font-weight: 900;
                color: #171717;
                padding: 12px;
            }

            QLabel#paid {
                background-color: #FCE8ED;
                color: #C83D61;
                font-size: 16px;
                font-weight: bold;
                padding: 10px;
                border-radius: 8px;
            }

        """)

    def show_receipt(self):
        self.save_booking_info()
        self.pages.setCurrentWidget(self.receipt_page)

    def save_booking_info(self):
        bookinginfo = []

        bookinginfo.append({
            "booking_id": bookingid,
            "date": date_rn,
            "time": time_rn,
            "bus_no": bus_no,
            "boarding_stop": bus_routes[bus_no]['stops'][stop_no1],
            "destination_stop": bus_routes[bus_no]['stops'][stop_no2],
            "no_of_tickets": count,
            "total_fare": total_fare,
            "payment_method": "Cash" if self.payment_choice == 1 else "Online"
        })

        file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "booking_history.json")

        if os.path.exists(file_path):
            with open(file_path, "r") as file:
                existing_data = json.load(file)
                if isinstance(existing_data, list):
                    bookinginfo = existing_data + bookinginfo
                else:
                    print("Error: Existing data is not a list. Overwriting with new data.")

        with open(file_path, "w") as file:
            json.dump(bookinginfo, file, indent=4)
            print(f"Booking information saved to {file_path}")


def main():
    app = QApplication(sys.argv)

    window = PaymentWindow(payment_choice)
    window.show()

    sys.exit(app.exec_())

main()