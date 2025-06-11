#Python weather API
import sys
import requests
from PyQt5.QtWidgets import QApplication,QWidget,QPushButton,QLineEdit,QLabel,QVBoxLayout
from PyQt5.QtCore import Qt

class Weather_API(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Weather API")
        self.city_label = QLabel("Enter City Name :", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather",self)
        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()

    def initUI(self):
        vbox = QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)


        self.setLayout(vbox)


        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")
        self.get_weather_button.setObjectName("get_weather_button")
        self.city_label.setObjectName("city_label")
        
        self.setStyleSheet("""
                QLabel, QPushButton{
                           font-family: calibri;
                            }
                QLabel#city_label{
                           font-size: 40px;
                           font-style: italic;}
                QLineEdit#city_input{
                           font-size: 30px;
                           font-style: bold;}
                QPushButton#get_weather_button{
                           font-size: 30px;
                           font-weight: bold;}
                QLabel#temperature_label{
                           font-size: 75px;
                           font-weight: bold;}
                QLabel#emoji_label{
                           font-size: 150px;
                           font-family: Segoe UI emoji;}
                QLabel#description_label{
                           font-size: 75px;
                           font-style: italic;}                
""")
        self.get_weather_button.clicked.connect(self.get_weather)

    
    def get_weather(self):
        my_api = "802ccea723f5a4089c250e3cf5a11acb"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={my_api}"
        try:
            response = requests.get(url)
            data = response.json()
            response.raise_for_status()       # to give the status of the response weather working or error
        
            if data["cod"] == 200:
                self.display_weather(data)
        except requests.exceptions.HTTPError as http_error: # error due to invalid city name
            match response.status_code:
                case 400:
                    self.display_error("Bad request \nCheck you input !")
                case 401:
                    self.display_error("Unauthorized \nInvalid API Key !")
                case 403:
                    self.display_error("Forbidden \nAccess is Denied !")
                case 404:
                    self.display_error("Not found \nCity Not found !")
                case 500:
                    self.display_error("Internal server error \nTry again Later !")
                case 502:
                    self.display_error("Bad gateway \nInvalid response from the server !")
                case 503:
                    self.display_error("Service is unavailable \nServer is down !")
                case 504:
                    self.display_error("Gateway timeout \nNo response from the server !")
                case _:
                    self.display_error(f"HTTp error \nError code : {http_error}")
                
        except requests.exceptions.ConnectionError:
            self.display_error("Connection problem \nCheck your internet connection")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects \nCheck the URL")
        except requests.exceptions.Timeout:
            self.display_error("Timeout error \nThe request is timed out")               
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error\nError Code : {req_error}")
    def display_error(self, message):
        self.temperature_label.setText(message)
        self.temperature_label.setStyleSheet("font-size: 30px;"
                                            "font-style: italic;"
                                            "font-family: calibri;")
        self.emoji_label.clear()
        self.description_label.clear()
    def display_weather(self, data):
        temp = data["main"]["temp"]
        temp_c = temp - 273.15
        self.temperature_label.setStyleSheet("font-size: 75px;")
        self.description_label.setStyleSheet("font-size: 35px;" \
        "font-style: italic;" \
        "font-weight: bold")
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]
        
        self.temperature_label.setText(f"{temp_c:.2f}°C")
        self.description_label.setText(weather_description)
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
    @staticmethod # doesn't depend on any class tey tend to be different(doesn't require self)
    def get_weather_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 701 <= weather_id <= 741:
            return "🌫️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return ""


def main():
    app = QApplication(sys.argv)
    window = Weather_API()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()