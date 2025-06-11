
# Multithreading = Used to perform multipole tasks concorently (multitasking) #                   Good for I/O bound tasks like reading files or fetching data from the APIs #
#                   Threading.Thread(target=my_function)
import threading
import time 
def take_trash():
    time.sleep(3)
    print("You Cleaned the trash !!")
def walk_dog(first,last):
    time.sleep(8)
    print(f"You finished walking with {first} {last}")
def got_mail():
    time.sleep(4)
    print("You got a mail !!")


chore1 = threading.Thread(target=take_trash)
chore2 = threading.Thread(target=walk_dog,args=("Scooby","Doo"))
chore3 = threading.Thread(target=got_mail)

chore1.start()
chore2.start()
chore3.start()


chore1.join()# To get the print satement all getting all the chores completed after completng onlAS DSASHDasdSSy
chore2.join()
chore3.join()

print("ALL TASKS ARE COMPLETED !!")

