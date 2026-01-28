# PyQt5 QLabels
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel  #these will helps us to display the label widgets which can show text or photos
from PyQt5.QtGui import QFont #for the font selection
from PyQt5.QtCore import Qt #class of qt is used for alignment



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        label=QLabel("Hello", self) #self will be the window object which is the parent window
        label.setFont(QFont("Arial", 30)) #here arial is the font and 30 is the size
        #for the geometry of the font/text
        label.setGeometry(0,0,500,100)
        label.setStyleSheet("color: blue;"
                            "background-color: red;"
                            "font=weight: bold;"
                            "font-style: italics;"
                            "text-decoration- underline;") #these are css type properties like color etc hence we have to end the properties with a semicolon and also we can use the rgb and hexa decimal values for the color instead of just writing the name
        #label.setAlignment(Qt.AlignTop) #vertically Top
        #label.setAlignment(Qt.AlignBottom) #vertically Bottom
        #label.setAlignment(Qt.AlignVCenter) #vertically center
        

        #label.setAlignment(Qt.AlignHRight) #horizontally right
        #label.setAlignment(Qt.AlignHCenter) #horizontally Center
        #label.setAlignment(Qt.AlignHLeft) #horizontally left
        # we can combine the horizontal and vertical both alignment
        #label.setAlignment(Qt.AlignHCenter | Qt.AlignTop) #| is for or operator (center and top)
        #label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)#(center and bottom)
        #label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter)#(center and center)
        #sgortcut to align center and center
        label.setAlignment(Qt.AlignCenter)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()