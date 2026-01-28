# PyQt5 setStyleSheet
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget,QHBoxLayout


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button1=QPushButton("#1")
        self.button2=QPushButton("#2")
        self.button3=QPushButton("#3") #since we are using the layout mananager we dont need the self argumeent

        self.initUI()

    def initUI(self):
        #since the mainwindow class has its own format for the layouts and the layout mananger cant be used in the mainwindow class because of this reason and hence we are first using a central widget and then assigning it in the main window class
        centralwidget=QWidget()
        self.setCentralWidget(centralwidget)
#now we are going to form the layout
        hbox=QHBoxLayout()
        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)

        #to horizontally align the widgets
        centralwidget.setLayout(hbox)
        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")


        #now we are going to apply css like properties
#instead of typing the the properties individually we can apply to the main window
        self.setStyleSheet("""     
QPushButton{font-size: 40px; font-family: Arial; padding: 15px 75px; margin: 25px;border: 3px solid; border-radius: 15px;} 
                           QPushButton#button1{background-color: hsl(0, 100%, 64%);}
                           QPushButton#button2{background-color: hsl(122, 100%, 64%);}
                           QPushButton#button3{background-color: hsl(204, 100%, 64%);}


                           QPushButton#button1:hover{background-color: hsl(0, 100%, 84%);}
                           QPushButton#button2:hover{background-color: hsl(122, 100%, 84%);}
                           QPushButton#button3:hover{background-color: hsl(204, 100%, 84%);}
                           """) #we have use three quotes bcoz we have to write large string code and hence by thru 3 quotes we can write directly
        #first to be clear we are changing not individually we are changing the style format of whole grouo of push button  
        #margin is the space between the widgets, padding is the space between the text inside the widget and its border here 15 is the vertical space and 75 is the horizontal
#border radius is to make then round
#these hsl is also a way of writing the color and normally color can also be written and also the hover method is to change the properties when we hover the cursor above it

# we have change the styling of the whole class yet and if we want to add some different properties to the individual button we have to first set them as their object name

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
