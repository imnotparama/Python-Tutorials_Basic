#  for loops = execute a block of code to a fixed number of times
#               you can iterate over a string, range , sequence etc# not integers

for x in reversed(range (1,11)):# (inclusive, exclusive)
    print(x)
print("Happy Birthday !!")

phone_number = "9176020504"
for y in phone_number:
    print(" ")
    print(y)

for z in range(1,11):
    if z == 9: #Continue function skip a process and continue to the next
        continue
    else:
        print(z)
