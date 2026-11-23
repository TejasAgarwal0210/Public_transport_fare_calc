import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QMessageBox, QMainWindow
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap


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


#choosing bus no and printing stops
while True:
    bus_no = input("Enter the bus number (or type 'q' to quit):")
    if bus_no.lower() == "q":
        break
    elif bus_no in bus_routes:
        print()
        print("---------------------------------------------------")
        print()
        print(f"Route for bus no {bus_no} {bus_routes[bus_no]['route']}:")
        print()
        for stop_no, stop_name in bus_routes[bus_no]['stops'].items():
            print(f"{stop_no}: {stop_name}")
        break
    elif bus_no not in bus_routes:
        print("Invalid bus number. Please try again.")

while True:
    while True:
        stop_no1 = int(input("Enter the stop no. from where u will board: "))
        if stop_no1 in bus_routes[bus_no]["stops"]:
            print(f"You will board at {bus_routes[bus_no]['stops'][stop_no1]}")
            break
        else:
            print("Invalid stop number. Please try again.")
            continue                                                                #to return back to start of loop
    confi = input("Are you sure about the stop no. from where u will board? (y/n): ")
    if confi.lower() == "y":
        print("BOARD DESTINATION: ", bus_routes[bus_no]['stops'][stop_no1])
        break
    elif confi.lower() == "n":
        print("Please re-enter the stop no. from where u will board.")
        continue
    else:
        print("Invalid input. Please enter 'y' or 'n'.")
        continue

while True:
    while True:    
        stop_no2 = int(input("Enter the stop no. where u will get down: "))
        if stop_no2 in bus_routes[bus_no]["stops"]:
            print(f"You will get down at {bus_routes[bus_no]['stops'][stop_no2]}")
            break
        else:
            print("Invalid stop number. Please try again.")
            continue                                                                #to return back to start of loop
    confi = input("Are you sure about the stop no. where u will get down? (y/n): ")
    if confi.lower() == "y":
        print("BOARDOFF DESTINATION: ", bus_routes[bus_no]['stops'][stop_no2])
        break
    elif confi.lower() == "n":
        print("Please re-enter the stop no. where u want to get down.")
        continue
    else:
        print("Invalid input. Please enter 'y' or 'n'.")
        continue

print()
print(f"Your boarding stop is: {bus_routes[bus_no]['stops'][stop_no1]}")
print(f"Your destination stop is: {bus_routes[bus_no]['stops'][stop_no2]}")
print()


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
elif stop_no1 == stop_no2:
    print("You are already at your destination stop. No fare applicable.")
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

count = int(input("Enter the number of tickets you want to book: "))
total_fare = count * fare
print(f"Total fare for {count} tickets is: Rs. {total_fare}")


#payment
while True:
    payment_method = input("Enter the payment method (1 : cash / 2 : online): ")
    if payment_method == "1" or payment_method.lower() == "cash":
        print("Payment successful. Please pay Rs.", total_fare, "in cash to the conductor.") 
        print()
        print("Thank you for using our bus service. Have a safe journey!")
        print("Please collect your receipt.")
        print("---------------------------------------------------")
        print(f"                  RTC {bus_no}")
        print(f"       date:9/11/26        time:00:12")
        print(f"             {bus_routes[bus_no]['stops'][stop_no1]}")
        print(f"                    TO")
        print(f"             {bus_routes[bus_no]['stops'][stop_no2]}")
        print(f"         No. of tickets: {count}")
        print(f"        Total Fare: Rs. ₹{total_fare}")
        print(f"     TO be paid in cash to the conductor")
        print("-----------------------------------------------------")
        break
    elif payment_method == "2" or payment_method.lower() == "online":
        print("Please complete the online payment by scanning the QR code.")

        class PaymentWindow(QWidget):
            def __init__(self):
                super().__init__()
                self.setWindowTitle("Online Payment")
                self.setGeometry(450, 250, 200, 200)
                self.button1 = QPushButton("Print Receipt", self)
                self.label1 = QLabel("Scan the QR code to \ncomplete the payment.", self)
                self.label2 = QLabel(self)
                self.label3 = QLabel(f"Total Fare: ₹{total_fare}", self)
                self.initUI()

            def initUI(self):
                vbox = QVBoxLayout()      
                
                vbox.addWidget(self.label1)
                vbox.addWidget(self.label2)
                vbox.addWidget(self.label3)
                vbox.addWidget(self.button1)

                vbox.setAlignment(self.label1, Qt.AlignCenter)
                vbox.setAlignment(self.label2, Qt.AlignCenter)
                vbox.setAlignment(self.label3, Qt.AlignCenter)
                vbox.setAlignment(self.button1, Qt.AlignCenter)

                self.setLayout(vbox)
                self.label1.setAlignment(Qt.AlignCenter)

                self.label2.setGeometry(100, 100, 100, 100)
                self.label2.setPixmap(QPixmap("qr_code.jpg").scaled(550, 250, Qt.KeepAspectRatio))  # Replace with the path to your QR code image

                self.label1.setStyleSheet("font-size: 24px;"
                                        "font-weight: bold;")
                self.label3.setStyleSheet("font-size: 35px;"
                                        "font-weight: bold;")
                self.button1.setStyleSheet("font-size: 28px;")


        def main():
            app = QApplication(sys.argv)
            window = PaymentWindow()
            window.show()
            sys.exit(app.exec_())

        main()

        break

    else:
        print("Invalid payment method. Please try again.")

