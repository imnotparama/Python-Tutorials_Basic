#PyQt5 Clock
import sys
from PyQt5.QtWidgets import QApplication,QWidget,QVBoxLayout,QLabel
from PyQt5.QtCore import QTimer,QTime,Qt
from PyQt5.QtGui import QFont,QFontDatabase
class digital_clock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel(self)
        self.timer = QTimer(self)
        self.initUI()
        self.update_time()
    def initUI(self):
        self.setWindowTitle("Digital Clock")
        self.setGeometry(500,400,500,220)

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("font-size: 150px;"
                                      "color: hsl(121, 100%, 50%);")
        self.setStyleSheet("background-color: black")
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)#1000 ms = 1 s

        #to set custom font Optional
        font_data = QFontDatabase.addApplicationFont("DS-DIGI.TTF")
        font_family = QFontDatabase.applicationFontFamilies(font_data)[0] # at index 0 we are working with a list
        my_font = QFont(font_family, 150)
        self.time_label.setFont(my_font)


    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)





def main():
    app=QApplication(sys.argv)
    window = digital_clock()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()