#PyQt5 stop watch
import sys
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QPushButton,QVBoxLayout,QHBoxLayout
from PyQt5.QtCore import Qt,QTime,QTimer

class stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        
        self.time = QTime(0,0,0,0)
        self.time_label = QLabel("00:00:00:00",self)
        self.start_button = QPushButton("Start",self)
        self.stop_button = QPushButton("Stop",self)
        self.reset_button = QPushButton("Reset",self)
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Stopwatch")

        vbox = QVBoxLayout()

        vbox.addWidget(self.time_label)
        self.time_label.setAlignment(Qt.AlignCenter)
        self.setLayout(vbox)


        hbox = QHBoxLayout()

        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)
        vbox.addLayout(hbox)# adding horizontal layout for avoiding error because self has onlu one set layout so adding hbox with vbox

        self.setStyleSheet("""
                           QPushButton,QLabel{
                           padding: 20px;
                           font-weight: bold;
                           font-family: calibri;}
                            QPushButton{
                           font-size: 50px;
                           color: hsl(0,0%,0%);
                           background-color: hsl(338, 98%, 50%);
                           border: 3px solid;
                           border-radius: 20px;
                           }
                           QLabel{
                           font-size: 50px;
                           background-color: hsl(159, 97%, 43%);
                           border-radius: 20px;}""")
        
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
        self.timer.timeout.connect(self.update_display)

    def start(self):
        self.timer.start(10) # 10ms
    def stop(self):
        self.timer.stop()
    def reset(self):
        self.timer.stop()
        self.time = QTime(0,0,0,0)
        self.time_label.setText(self.format_time(self.time))
    def format_time(self, time):
        hours = time.hour()
        minutes = time.minute()
        seconds = time.second()
        millisecond = time.msec() // 10 #dividing by 10 to give only two values
        return f"{hours:02}:{minutes:02}:{seconds:02}:{millisecond:02}"#format specifiers for first 2 numbers
    def update_display(self):
        self.time = self.time.addMSecs(10) # We are updating the time with 10 ms
        self.time_label.setText(self.format_time(self.time))
        
        



def main():
    app = QApplication(sys.argv)
    window = stopwatch()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()