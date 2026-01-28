import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QPushButton, QLabel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.label=QLabel("Hello",self)
        self.initUI()
        #lets now add some label

    def initUI(self):
        #here we are going to handle the user interface and the buttons and shit
        self.button=QPushButton("Click Me!", self) #well sirf iss line of code ko hum main constructor me nbhi likh sakte hai
        self.button.setGeometry(150,200,200,100)
        self.button.setStyleSheet("font-size: 30px; ")
        #now we have created a button but we have to conect the button with some function so the following is the useful function for this
        self.button.clicked.connect(self.onclick)

        self.label.setGeometry(150, 300, 200, 100)
        self.label.setStyleSheet("font-size: 50px; ")
    
    def onclick(self):
        print("Button Clicked!")
        #but still the msg will not be visible we need to create a signal and slot for this button which will be in the main window
        self.button.setText("Good Bye! ")
        #if we use only button instead of self. it will be a local button and the window will be terminated because of some error
        #to diable the button after clicking it do the following
        #self.button.setDisabled(True)



if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())