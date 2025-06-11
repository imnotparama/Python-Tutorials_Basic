# Radio buttons
import sys
from PyQt5.QtWidgets import QApplication,QMainWindow,QRadioButton,QButtonGroup,QLabel

class Mainwindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.radio1 = QRadioButton("VISA", self)
        self.radio2 = QRadioButton("Passport",self)
        self.radio3 = QRadioButton("CreditVard",self)
        self.radio4 = QRadioButton("DebitCard",self)
        self.radio5 = QRadioButton("GiftCard",self)
        self.setWindowTitle("Radio Buttons")
        self.buttongroup1 = QButtonGroup(self)
        self.buttongroup2 = QButtonGroup(self)     
        self.InitUI()
    def InitUI(self):
        self.radio1.setGeometry(0,0,300,70)
        self.radio2.setGeometry(0,50,300,70)
        self.radio3.setGeometry(0,100,300,70)
        self.radio4.setGeometry(0,150,300,70)
        self.radio5.setGeometry(0,200,300,70)
        self.setStyleSheet("QRadioButton{"
                            "font-size: 45px;"
                            "font-family: Arial;"
                            "font-style: italic;"
                            "padding: 10px;"
                            "}")
        
        self.buttongroup1.addButton(self.radio1)
        self.buttongroup1.addButton(self.radio2)
        self.buttongroup2.addButton(self.radio3)
        self.buttongroup2.addButton(self.radio4)
        self.buttongroup2.addButton(self.radio5)

        self.radio1.toggled.connect(self.radio_checked)
        self.radio2.toggled.connect(self.radio_checked)
        self.radio3.toggled.connect(self.radio_checked)
        self.radio4.toggled.connect(self.radio_checked)
        self.radio5.toggled.connect(self.radio_checked)

        def radio_button_changed(self):
            radio_button = self.sender()  #Function that returns radio_button corresponding to the button
            if radio_button.isChecked():
                print(f"{radio_button.text()} is selected !!")

def main():
    app = QApplication(sys.argv)
    window = Mainwindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()