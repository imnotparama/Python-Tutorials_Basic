#validate user input exercise
#1. username is no more than 12 characters
#2. username not contain spaces
#3. username must not contain digits

username = input("Enter your name : ")
if len(username) > 12 :
    print("The Maximum number of letters can be written is 12.")
elif username.find(" ") == 1:# Where 1 is the number of spaces.
    print("Your name must not contain spaces.")
elif not username.isalpha():
    print("Your name does not contains any number. ")
else:
    print(f"Welcome {username}.")


