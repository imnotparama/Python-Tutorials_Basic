import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel,QHBoxLayout,QVBoxLayout,QWidget,QGridLayout #QAPPlication = Backbone and QMainWindow = contains essentials
from PyQt5.QtGui import QIcon, QFont, QPixmap # to add Icon QLabel = css like function in python
from PyQt5.QtCore import Qt
class Mainwindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My First GUI!!")
        self.setGeometry(700, 300, 500, 500)#(position x,y and width and height in px)
        self.setWindowIcon(QIcon("image_icon.jpg"))
        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        #label = QLabel("Hello Parama !!", self)
        #label.setFont(QFont("Bold", 25))
        #label.setStyleSheet("color: #e8f033;"
        #                    "font-style: italic;"
        #                   "background-color: #ff2d00;"
        #                    "font-weight: bold;"
        #                    "text-decoration: underline;")
        #label.setGeometry(0,0,250,250)
        label2 = QLabel("2*",self) 
        label3 = QLabel("3*",self)
        label4 = QLabel("4*",self)
        label5 = QLabel("5*",self)
        label6 = QLabel("6*",self)

        label2.setStyleSheet("background-color:blue")
        label3.setStyleSheet("background-color:red")
        label4.setStyleSheet("background-color:yellow")
        label5.setStyleSheet("background-color:grey")
        label6.setStyleSheet("background-color:violet")
       

        vbox = QGridLayout()
        vbox.addWidget(label2, 0, 0)
        vbox.addWidget(label3, 0, 1)
        vbox.addWidget(label4, 0, 2)
        vbox.addWidget(label5, 1, 0)
        vbox.addWidget(label6, 1, 1)

        central_widget.setLayout(vbox)
       
       
       
        #label.setAlignment(Qt.AlignBottom)
        #label.setAlignment(Qt.AlignCenter)
        #label.setAlignment(Qt.AlignTop)
        #label.setAlignment(Qt.AlignRight)
        #label.setAlignment(Qt.AlignLeft)
        #label.setALignment(Qt.AlignHcenter)#(Horizontally center)
        #label.setAlignment(Qt.ALignVcenter)#(Vertically center)

        #pixmap = QPixmap("image_icon.jpg")
        #label.setPixmap(pixmap)
        #label.setScaledContents(True)
        #label.setGeometry((self.width() - label.width())//2, # self
        #                  (self.height() - label.height())//2, # // 2 becoause for to place in center
        #                  label.width(),
        #                  label.height())


def main():
    app = QApplication(sys.argv)
    window = Mainwindow()
    window.show()
    sys.exit(app.exec_())



if __name__ == "__main__":
    main()
