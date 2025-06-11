#Line edit'
import sys
from PyQt5.QtWidgets import QApplication,QMainWindow,QLabel,QLineEdit,QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.setWindowTitle("Line edits")
        self.lineedit = QLineEdit(self)
        self.button = QPushButton("Submit",self)
        self.label  = QLabel("Enter your name :",self)
        self.InitUI()

    
    def InitUI(self):
        self.lineedit.setGeometry(205,0,200,50)
        self.lineedit.setStyleSheet("font-size: 25px;"
                                    "font-style: italic;")   
        self.button.setGeometry(205,50,100,50)     
        self.button.setStyleSheet("font-size: 25px;"
                                    "font-style: bold;")
        self.label.setGeometry(0,0,200,50)
        self.button.clicked.connect(self.submit)
        self.lineedit.setPlaceholderText("Enter your name")
        self.label.setStyleSheet("font-size: 25px;"
                                    "font-style: italic;")
    def submit(self):
        print("You clicked the button")
        text = self.lineedit.text()
        print(f"Hi {text}")








def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()