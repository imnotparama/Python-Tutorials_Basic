#Python writing files 
import csv 
txt_data = ["Spongebob","Squidward","Patrick","Crab"]

file_path = "test.txt"

with open(file_path, "w") as file:
    for data in txt_data:
        file.write(data + "\n")
    print(f"The file {file_path} was created !!")
# a = append
# x = create and add text

#to write a csv file (Comma seperated Values)

employees = [["Name","Age","Role"],
            ["Spongbob",30,"Electrician"],
            ["Gopal",50,"Painter"],
            ["Pandi",70,"Driver"]]

file_path_ = "text.csv"
with open (file_path_,"w",newline="") as file:
    writer = csv.writer(file)
    for rows in employees:
        writer.writerow(rows)
    print(f"The csv file {file_path_} was created")
