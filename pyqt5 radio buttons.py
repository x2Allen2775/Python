 #PyQt5 radio buttons
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QRadioButton, QButtonGroup

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.radio1=QRadioButton("Visa", self)
        self.radio2=QRadioButton("Mastercard", self)

        self.radio3=QRadioButton("Gift Card", self)
        self.radio4=QRadioButton("instore", self)
        self.radio5=QRadioButton("online", self)

        #by default these radiobuttons will be within same group means if i make two more buttons of mode of payment not type of card so i will need to slelect two options but since they are in the same group until they are coded differently i will only be able to select 1 which should not be there
#hence we will now separate them according to our need
        self.buttongroup1=QButtonGroup(self)
        self.buttongroup2=QButtonGroup(self)

        self.initUI()

    def initUI(self):
        self.radio1.setGeometry(0,0, 300, 50)
        self.radio2.setGeometry(0,50, 300, 50)
        self.radio3.setGeometry(0,100, 300, 50)
        self.radio4.setGeometry(0,150, 300, 50)

        self.radio5.setGeometry(0,200, 300, 50)


        #rather then individually sheetstylying each w can do to every button with single code
        self.setStyleSheet("QRadioButton{""font-size: 40px;""font-family: Arial""padding: 10px""}") #padding is the space between its content and its border
        self.buttongroup1.addButton(self.radio1)
        self.buttongroup1.addButton(self.radio2)
        self.buttongroup1.addButton(self.radio3)
        self.buttongroup2.addButton(self.radio4)
        self.buttongroup2.addButton(self.radio5)
    
        self.radio1.toggled.connect(self.radiobuttonchanged)
        self.radio2.toggled.connect(self.radiobuttonchanged)
        self.radio3.toggled.connect(self.radiobuttonchanged)
        self.radio4.toggled.connect(self.radiobuttonchanged)
        self.radio5.toggled.connect(self.radiobuttonchanged)
        


#The above five lines of code are codedd to regroup each to be in separate group according to our need

    #now we will send signal to each check box to do what we want them to do
    def radiobuttonchanged(self):
        #we will make a local radio button variable to store what the user have entered
        radiobutton=self.sender()
        if radiobutton.isChecked():
            print(f"{radiobutton.text()}  is selected")
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())