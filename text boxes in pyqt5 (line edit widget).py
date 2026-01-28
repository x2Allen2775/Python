# PyQt5 LineEdit
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        #to create line edit widget
        self.lineedit=QLineEdit(self)
#to show somethiing after writing the text
        self.button=QPushButton("Submit", self)
        self.initUI()

    def initUI(self):
        self.lineedit.setGeometry(10, 10, 200, 40)
        self.button.setGeometry(210,10,100,40)
        self.lineedit.setStyleSheet("font-size: 25px;"
                                   "font-family: Arial;")
        self.button.setStyleSheet("font-size: 25px;"
                                   "font-family: Arial;")
        #for providing a text inside the text box to be displayed do the following
        self.lineedit.setPlaceholderText("Enter You Name")
        self.button.clicked.connect(self.submit)

    def submit(self):
        text=self.lineedit.text()
        print(f"Hello {text}")
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
