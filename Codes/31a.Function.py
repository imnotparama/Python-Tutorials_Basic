#return = staement used to end a function 
#         and send the result back to the caller

def username(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last
#calling the function
full_name = username("paramesh","waran")
print(full_name)

def add(num_1,num_2):
    z = num_1 + num_2
    return z
#calling the function
print(add(9, 9))  
