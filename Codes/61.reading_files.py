#python reading files
import csv 
file_path = "text.csv"
try:
    with open(file_path, "r")  as file:
        #print(file.read())
        content = csv.reader(file)
        for line  in content:
            print(line[2])

except FileNotFoundError:
    print("The file was not founded !")