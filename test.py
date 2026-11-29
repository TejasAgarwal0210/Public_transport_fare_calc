# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QMessageBox, QMainWindow
# from PyQt5.QtCore import Qt
# from PyQt5.QtGui import QPixmap



# class PaymentWindow(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Online Payment")
#         self.setGeometry(450, 250, 200, 200)
#         self.button1 = QPushButton("Print Receipt", self)
#         self.label1 = QLabel("Scan the QR code to \ncomplete the payment.", self)
#         self.label2 = QLabel(self)
#         self.label3 = QLabel(f"Total Fare: ₹", self)
#         self.initUI()

#     def initUI(self):
#         vbox = QVBoxLayout()      
        
#         vbox.addWidget(self.label1)
#         vbox.addWidget(self.label2)
#         vbox.addWidget(self.label3)
#         vbox.addWidget(self.button1)

#         vbox.setAlignment(self.label1, Qt.AlignCenter)
#         vbox.setAlignment(self.label2, Qt.AlignCenter)
#         vbox.setAlignment(self.label3, Qt.AlignCenter)
#         vbox.setAlignment(self.button1, Qt.AlignCenter)

#         self.setLayout(vbox)
#         self.label1.setAlignment(Qt.AlignCenter)

#         self.label2.setGeometry(100, 100, 100, 100)
#         self.label2.setPixmap(QPixmap("qr_code.jpg").scaled(550, 250, Qt.KeepAspectRatio))  # Replace with the path to your QR code image

#         self.label1.setStyleSheet("font-size: 24px;"
#                                   "font-weight: bold;")
#         self.label3.setStyleSheet("font-size: 35px;"
#                                   "font-weight: bold;")
#         self.button1.setStyleSheet("font-size: 28px;")


# def main():
#     app = QApplication(sys.argv)
#     window = PaymentWindow()
#     window.show()
#     sys.exit(app.exec_())

# main()

# while True:
#     try:
#         count = int(input("Enter the number of tickets you want to book: "))
#         if count > 0:
#             break
#         else:
#             print("Invalid input. Please enter a positive integer for the number of tickets.")
#     except ValueError:
#         print("Invalid input. Please enter a valid integer for the number of tickets.")

# bookinginfo = {}

# bookinginfo.append({
#     "booking_id": bookingid,
#     "date": date_rn,
#     "time": time_rn,
#     "bus_no": bus_no,
#     "boarding_stop": bus_routes[bus_no]['stops'][stop_no1],
#     "destination_stop": bus_routes[bus_no]['stops'][stop_no2],
#     "no_of_tickets": count,
#     "total_fare": total_fare,
#     "payment_method": "Cash" if payment_choice == 1 else "Online"
# })

# file_path = "C:/Users/tejas/Desktop/cse assignment(PTFC)/booking_history.json"

# with open(file_path, "w") as file:
#     json.dump(bookinginfo, file, indent=4)
#     print(f"Booking information saved to {file_path}")