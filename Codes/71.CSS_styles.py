#PyQt5 Styles
import sys
from PyQt5.QtWidgets import QApplication,QMainWindow,QWidget,QHBoxLayout,QPushButton


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button1 = QPushButton("#1") 
        self.button2 = QPushButton("#2")
        self.button3 = QPushButton("#3")
        self.InitUI()
    def InitUI(self):    
        control_widget = QWidget()
        self.setCentralWidget(control_widget)

        hbox = QHBoxLayout()

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)

        control_widget.setLayout(hbox)

        self.button1.setObjectName('button1')
        self.button2.setObjectName('button2')
        self.button3.setObjectName('button3')
        self.setStyleSheet("""                                                          
            QPushButton{
                font-size: 40px;
                font-family: Arial;
                padding: 15px 75px;
                margin: 25px;
                border: 5px solid;
                border-radius: 15px;
            }
            QPushButton#button1{
                    background-color: hsl(0, 80%, 50%)
            }               
            
            QPushButton#button2{
                    background-color: hsl(119, 80%, 50%)
            } 
            QPushButton#button3{
                    background-color: hsl(235, 80%, 50%)
            }
""")
    #Case sensitive
    # padding = space between the button and the tect inside verticalpx horixontalpx
    # margin = space between two buttons
    # border = black border around the button solid is important
    # border-radius = rounded border 
    #hsl = hue,saturation,lightness
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()