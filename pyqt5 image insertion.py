# PyQt5 images
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QPixmap# this helps us to manipulate use edit the images, for this we will first load the image to pixmap which will convert it to label and then we can use it thru label function


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 1000, 1000)

        label=QLabel(self) # as we know that the self is the parent class whikle the label is like the child 
        label.setGeometry(0,0,500,500) #x,y,width, height


        #we will create a pixmap object
        pixmap=QPixmap("/Users/allen2775/Desktop/pythong starting/cringeguipic.jpg")
        label.setPixmap(pixmap) #this is done becoz without it it wont show the image and also now the image will be not set according to the pixels we set earlier means if the image is bigger that that it will be cut out for that to cure we do the following
        label.setScaledContents(True)


        label.setGeometry((self.width()-label.width())//2,
                          (self.height()-label.height())//2,  #see for left and top justified the value should be 0 and for right and bottom we can use the formula directed and for making it centre relative to the window size we can divide it by 2 but we will use the //2 not/2 as we need to be approximately to the nearedst integer not decimal values

                          label.width(),
                          label.height())
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()