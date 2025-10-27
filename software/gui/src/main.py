# Main entry point for the GUI of the Capillary Isoelectric Focusing Machine

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Capillary Isoelectric Focusing Machine GUI")
        self.setGeometry(100, 100, 800, 600)

        layout = QVBoxLayout()
        label = QLabel("Welcome to the Capillary Isoelectric Focusing Machine GUI")
        layout.addWidget(label)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()