import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout,QHBoxLayout

from PyQt5.QtCore import QTimer, QTime, Qt

class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time=QTime(0,0,0,0)  #we have made an object of the time 
        self.timelabel=QLabel("00:00:00.00", self)
        self.startbutton=QPushButton("Start",self)
        self.stopbutton=QPushButton("Stop",self)
        self.resetbutton=QPushButton("Reset",self)
        self.timer=QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("StopWatch")

        vbox=QVBoxLayout()
        vbox.addWidget(self.timelabel)
        
        
        self.setLayout(vbox)
        self.timelabel.setAlignment(Qt.AlignCenter)
#yet we have aligned the buttons widgets in the vertical line we will cut them from it and will put themin horizontal pos
        hbox=QHBoxLayout()
        hbox.addWidget(self.startbutton)
        hbox.addWidget(self.stopbutton)
        hbox.addWidget(self.resetbutton)

        vbox.addLayout(hbox) #we have added them to vertically aligned with the timer widget hence vbox.layout kara hai
        self.setStyleSheet("""
                           QPushButton, QLabel{padding:20px;
                           font-weight: bold;
                           font-family: calibri}
QPushButton{
                           font-size: 50px;

                           }
                           QLabel{
                           font-size: 120px;
                           background-color: hsl(200,100%,85%);
                           border-radius: 20px;}
""")
        self.startbutton.clicked.connect(self.start)
        self.stopbutton.clicked.connect(self.stop)
        self.resetbutton.clicked.connect(self.reset)
        self.timer.timeout.connect(self.updatedisplay)
                                         
    def start(self):
        self.timer.start(10)


    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time=QTime(0,0,0,0)
        self.timelabel.setText(self.formattime(self.time))

    def formattime(self, time):
        hours=time.hour()
        minutes=time.minute()
        seconds=time.second()
        milliseconds=time.msec()//10 #since our watch is showing three digits we will use// (integer division) to eliminate that

        return f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"

    def updatedisplay(self):
        self.time=self.time.addMSecs(10)
        self.timelabel.setText(self.formattime(self.time))

if __name__=="__main__":

    app=QApplication(sys.argv)
    stopwatch=Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())