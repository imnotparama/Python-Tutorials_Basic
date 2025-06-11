import sys
from PyQt5.QtWidgets import QApplication,QMainWindow,QLabel,QCheckBox
from PyQt5.QtCore import Qt
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.setWindowTitle("Check Boxes")
        self.checkbox = QCheckBox("Have you completed your breakfast ?", self)
        self.InitUI()


    def InitUI(self):
        self.checkbox.setGeometry(0,0,500,200)
        self.checkbox.setStyleSheet("font-style: bold;"
                                    "font-size: 25px")
        self.checkbox.setChecked(False)
        self.checkbox.stateChanged.connect(self.Checked)
        
    def Checked(self, state):
        if state == Qt.Checked:
            print("Have a great Day !!")
        else:
            print("Have your breakfast as soon as possible !")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
if __name__ == "__main__":
    main()