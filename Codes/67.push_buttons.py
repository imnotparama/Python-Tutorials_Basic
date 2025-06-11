import sys
from PyQt5.QtWidgets import QApplication,QMainWindow,QPushButton,QLabel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Push Buttons")
        self.setGeometry(700,300,500,500)
        self.setStyleSheet("background-color: white")
        self.label = QLabel("Hello !!", self)
        self.label.setStyleSheet("font-style: italic;"
                                "font-size: 50px;")
        self.label.setGeometry(150,100,200,100)
        self.InitUI()


    def InitUI(self):
        self.button = QPushButton("Click Me!!", self)
        self.button.setGeometry(150,200,200,100)
        self.button.setStyleSheet("font-size: 30px")
        self.button.clicked.connect(self.onclick)#signal.connect(slot)

    def onclick(self):
        print("Button Clicked!!")
        self.button.setText("Clicked!!")
        self.button.setStyleSheet("background-color: red;"
                                  "font-style: bold;"
                                  "font-size: 50px;"
                                  )
        self.setStyleSheet("background-color: black")
        self.button.setDisabled(True) # makes it unuseable after one use
        self.label.setText("    You are already under my genjutsu!!")
        self.label.setStyleSheet("font-style: Bold;"
                                 "color: white;"
                                 "font-size: 10px")



def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
if __name__ == "__main__":
    main()