import sys
import time
import requests
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import QThread, Signal, Qt


class PriceWorker(QThread):
    
    data_fetched = Signal(str)

    def run(self):
        
        print("Runner: Starting background work...")
        
        while True:
            try:
                url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
                response = requests.get(url)
                data = response.json()
                price = data['bitcoin']['usd']
                
                # Send price to the Main Thread
                self.data_fetched.emit(str(price))
                
            except Exception as e:
                self.data_fetched.emit("Error")

            time.sleep(5)

# --- (Main Window) ---
class CryptoDashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Neo's Real-Time Dashboard")
        self.resize(300, 150)
        
        # Layout
        self.layout = QVBoxLayout()
        
        # UI Elements
        self.label = QLabel("Waiting for data...")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 28px; font-weight: bold; color: #2c3e50;")
        
        self.status_text = QLabel("Status: Connecting...")
        
        self.layout.addWidget(self.label)
        self.layout.addWidget(self.status_text)
        self.setLayout(self.layout)

        # Create the worker thread
        self.worker = PriceWorker()
        
        # Connect the signal to a function (Slot)
        self.worker.data_fetched.connect(self.update_ui)
        
        # Tell the worker to start running
        self.worker.start()

    # This function runs when the Main Thread hears the signal
    def update_ui(self, price_text):
        self.label.setText(f"${price_text}")
        self.status_text.setText("Status: Live Updates Active")

# --- Run the App ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CryptoDashboard()
    window.show()
    sys.exit(app.exec())