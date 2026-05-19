import sys
import socket
from PySide6.QtWidgets import QApplication, QDialog, QTableWidgetItem
from PySide6.QtCore import QTimer
from ui_network_scanner import Ui_Dialog

class NetworkScanner(QDialog):
    def __init__(self):
        super().__init__()
        #Load the UI generated from Qt Designer
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        
        #Configure the table widget (3 columns: Port,Service,Status)
        self.ui.tableWidget.setColumnCount(3)
        self.ui.tableWidget.setHorizontalHeaderLabels(["Port", "Service", "Status"])
        self.ui.pushButton.clicked.connect(self.start_scan)
        
        #Initialise scanning variables
        self.current_port = 1 #Current port being scanned
        self.target = "" #Target IP
        self.max_port = 500 #Maximum port range to scan

    def start_scan(self):
        self.ui.tableWidget.setRowCount(0) #Clear previous scan results
        self.target = self.ui.lineEdit.text() #Get target IP from  Input field
        self.current_port = 1
        #Stop if no target is provided
        if not self.target:
            return
            
        self.ui.pushButton.setEnabled(False)#Disable button during scanning 
        self.timer = QTimer()
        self.timer.timeout.connect(self.scan_next_port)
        self.timer.start(10)  # Scanne un port toutes les 10ms

    def scan_next_port(self):
        if self.current_port >= self.max_port:
            self.timer.stop()
            self.ui.pushButton.setEnabled(True)
            return
        #Get current port and increment for next iteration    
        port = self.current_port
        self.current_port += 1
        
        try:
            #Create a TCP socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.1)  #Set a short timeout for fast scanning 
            if sock.connect_ex((self.target, port)) == 0: #Try to connect to the target port
                try:
                    service = socket.getservbyport(port) #To identify service name(HTTPS,SSH,etc.)
                except:
                    service = "unknown"
                
                row = self.ui.tableWidget.rowCount() #Insert a new row in the table for open ports
                self.ui.tableWidget.insertRow(row)
                self.ui.tableWidget.setItem(row, 0, QTableWidgetItem(str(port)))
                self.ui.tableWidget.setItem(row, 1, QTableWidgetItem(service))
                self.ui.tableWidget.setItem(row, 2, QTableWidgetItem("OPEN"))
            sock.close() #Close socket after checking
        except:
            pass #Ignore errors

app = QApplication(sys.argv)
#Create main window (scanner dialog)
window = NetworkScanner()
window.show()
#Start Qt event loop
sys.exit(app.exec())