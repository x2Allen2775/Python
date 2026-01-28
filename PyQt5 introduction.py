#PyQt5 introduction
#creating gui Graphical user interface in python


import sys #sys — System-specific parameters and functions

#This module provides access to some variables used or maintained by the interpreter and to functions that interact strongly with the interpreter. It is always available.

from PyQt5.QtWidgets import QApplication, QMainWindow
#for the icon beside the name
from PyQt5.QtGui import QIcon

class MainWindow(QMainWindow):
    #we are inheriting form the Qmainwindow to customize our own window
    def __init__(self):
        super().__init__()
        #this is if we want to pass any arguments to the qmai n window class but we now dont have any argument to send
        self.setWindowTitle("My cool first GUI")
# for setting of the title name
        self.setGeometry(0,0,500,500) # its is set like 0, 0 are the coordinates of the window where it will first pop up and then 500, 500 is the size of the window in which it will first pop up
        self.setWindowIcon(QIcon("/Users/allen2775/Desktop/pythong starting/cringe gui pic.jpg"))
def main():
    app=QApplication(sys.argv) #sys.argv allows the qappliction to proceess any command line arguments intended for it
    #or we can pass an empty list instead of sys.argv but we can be precautious to future proof our code
    window = MainWindow() #but this wont show the window bcoz its default method is to hide it
    window.show()
    sys.exit(app.exec_()) #this exit method ensures a clean exit of the window
#exeec is for execute it handles user input and handles event like pressing keys button etc

if __name__=="__main__":
    main()

    