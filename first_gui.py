from PySide6.QtWidgets import QApplication, QDialog, QLineEdit, QPushButton                                                                                                                                                                                                                                                                                                                   
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Hello World Application")

        container = QWidget()
        self.setCentralWidget(container)

        layout = QVBoxLayout(container)

        label = QLabel("Label")
        label.setAlignment(Qt.AlignCenter)

        button = QPushButton("click")
        #button.clicked.connect(lambda: print("Button clicked"))
        button.clicked.connect(button_clicked)

        layout.addWidget(label)
        layout.addWidget(button)

        def button_clicked():
            print("TEST")
 
app = QApplication()

window = MainWindow()
window.show()

app.exec()