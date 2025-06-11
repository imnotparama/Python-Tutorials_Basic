# keyword argument : an argument preceded by an identifier
#                    helps with readablity 
#                    order of argument doesn't matter 
#                    1. positional,2. DEFAULT,3.keyword,4.arbitary

def hello(greetings, title,first_name,last_name):
    print(f"{greetings} {title} {first_name} {last_name}")

hello(last_name="Waran",first_name="Paramesh",greetings="Hello",title="Mr.")#Postion doesn't matter

#another example

for i in range(0,11):
    print(i, end= " ") #end is a keyword argument
print()
print("1","2","3","4","5", sep = "-")# sep = seperate is a keyword argumet

def get_phone(Country_code,phone_num):
    return f"+{Country_code}{phone_num}"
number =  get_phone(phone_num = "1234567890",Country_code = "91")
print(number) #keyword argument
