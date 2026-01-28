# PyQt5 layouts
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QHBoxLayout,QGridLayout
#see the widgets cant be directly created in the main window classs first create a generic widget then use the layout methods then use it in the main window classs in order to use the layout



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.initUI()




    def initUI(self): #this is a common practise to create separate functions in the main window class, it helps us create less mess and be organised
        centralwidget= QWidget() # this is a generic widget
        self.setCentralWidget(centralwidget) # this line of code will add the widget in the main window

        label1=QLabel("#1", self)
        label2=QLabel("#2", self)
        label3=QLabel("#3", self)
        label4=QLabel("#4", self)
        label5=QLabel("#5", self)
        label1.setStyleSheet("background-color: red;")
        label2.setStyleSheet("background-color: yellow;")
        label3.setStyleSheet("background-color: blue;")
        label4.setStyleSheet("background-color: green;")
        label5.setStyleSheet("background-color: purple;")
#from this only code only 5 will be visible as everything will be overlaped
#hence we will need layout manager

#hence we will first create/treat the verticle box layout
        #vbox= QVBoxLayout() #v for verticle
        #vbox.addWidget(label1)
        #vbox.addWidget(label2)
        #vbox.addWidget(label3)
       ## vbox.addWidget(label5)

        #centralwidget.serLayout(vbox)
        #by this the colored lines will be horizontal instead of vertical and if we change by hbox it will ve vertical instead of horizontal
        grid= QGridLayout() #Grid
        grid.addWidget(label1, 0,0)
        grid.addWidget(label2, 0, 1)
        grid.addWidget(label3, 1,0)
        grid.addWidget(label4,1,1)
        grid.addWidget(label5,2,2)

        centralwidget.setLayout(grid)
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()