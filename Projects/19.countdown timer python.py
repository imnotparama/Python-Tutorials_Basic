import time

my_time = int(input("Enter your time in seconds : "))

for s in range(my_time,0,-1):# we are using minus 1 because we need to the time from 1 to 10 to 10 to 1, we can also use reversed function
    seconds = s % 60 # where % is the remainder
    minutes = int(s / 60) % 60 #  Where minutes have 60 seconds and maximum value of minutes is 60 where the remainder of seconds can be added into minutes
    hours = int(s / 3600)  # Similarly for hours we are using int function to round of the values
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("Happy birthday !!")