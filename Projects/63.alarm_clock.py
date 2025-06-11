import pygame
import datetime
import time

def set_time(alarm_time):
    print(f"Alarm is set for : {alarm_time}")
    is_running = True
    my_sound = "Radiohead_-_No_Surprises_(ColdMP3.com).mp3"
    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)
    

        if current_time == alarm_time :
            print("Wake up !! ✨")
            
            pygame.mixer.init()
            pygame.mixer.music.load(my_sound)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(1)
            is_running = False
    time.sleep(1)





if __name__ == "__main__":
    alarm_time = input("Enter the time (HH:MM:SS) format : ")
    set_time(alarm_time)