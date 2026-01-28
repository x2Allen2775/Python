# PyQt5 Checkboxes
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QCheckBox
from PyQt5.QtCore import Qt



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)

        self.checkbox=QCheckBox("Do you like food?", self)
        self.initUI()

    def initUI(self):
        self.checkbox.setGeometry(10,0,500,100)
        #to stylize the checkbox
        self.checkbox.setStyleSheet("font-size: 30px;""font-family: Arial;")
        #see we have by default the checkboxes to be outchecked when ever opened the window but we can set it to be checked also by default
        self.checkbox.setChecked(False) #if true then it will be checked by default if false then it will be unchecked
        self.checkbox.stateChanged.connect(self.checkboxchanged)


    def checkboxchanged(self, state):
        if state==Qt.Checked: #we can use 2 or 0 instead of called qt.checked they have same value its just that this is more readable
         
         print("You like food")
        else:
            print("You do not like food")
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
