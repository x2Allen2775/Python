#python pyqt5 digital clock
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QVBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt
#for import of specific font
from PyQt5.QtGui import QFont,QFontDatabase



class DigitalClock(QWidget):
    #instead of inheriting from the main window widget we are going to inherit from the base class of QWidget
    def __init__(self):
        super().__init__()
        self.timelabel=QLabel(self)
        self.timer=QTimer(self)
        self.initUI()
        
    def initUI(self):
        #the designing part we are handeling in the initialing method
        self.setWindowTitle("Digital Clock")
        self.setGeometry(400,400,300,100)

        #layout mannager
        vbox=QVBoxLayout()
        vbox.addWidget(self.timelabel)
        self.setLayout(vbox)
        #now to centre align
        self.timelabel.setAlignment(Qt.AlignCenter)
        self.timelabel.setStyleSheet("font-size: 150px;"
                                     "color: hsl(154, 100%, 13%);")
        #since we are using our own font we would delete the arial font written in the setstyke sheet

        fontid=QFontDatabase.addApplicationFont("/Users/allen2775/Desktop/pythong starting/DS-DIGIT.TTF") #fontdata base method retreives the data from the application
        fontfamily=QFontDatabase.applicationFontFamilies(fontid)[0]#since the file consists of the list we are using index for it meaning we are retrieving the first element
        myfont=QFont(fontfamily,150) #150 is the size
        self.timelabel.setFont(myfont) #after this finally the font is set
        self.setStyleSheet("background-color: black;")
        #to update everysecond
        self.timer.timeout.connect(self.updatetime)
        self.timer.start(1000)  #1000 for thousanth second
        self.updatetime()

    #since the clock doesnt work yet we will create a method
    def updatetime(self):
        currenttime=QTime.currentTime().toString("hh:mm:ss AP") #to add am or pm we will add AP
        self.timelabel.setText(currenttime)
        #to set the text of label
        self.timelabel.setText(currenttime)

if __name__=="__main__":
    app=QApplication(sys.argv)
    #we are dong this to access from the cmd prompt we wont be doing this project but if we do so in the future
    clock=DigitalClock()
    clock.show()
    sys.exit(app.exec_())
     