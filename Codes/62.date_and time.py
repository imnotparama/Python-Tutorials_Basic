import datetime as dt

date = dt.date(2025,4,1)
today = dt.date.today()
time = dt.time(3,4,5)
now = dt.datetime.now()
now = now.strftime("%H:%M:%S and %d-%m-%Y")
print(now)
print(time)
print(today)
print(date)

target_datetime = dt.datetime(2025,4,1,12,1,18)# year,month,day,hour,minutes,seconds
current_datetime = dt.datetime.now()

if target_datetime > current_datetime:
    print("The date has not passed")
else :
    print("The date has been passed")