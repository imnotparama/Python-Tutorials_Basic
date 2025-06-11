# python file detection

import os

file_path = "test.txt"

if os.path.exists(file_path):
    print(f"{file_path} exists")
    if os.path.isfile(file_path):
        print("This is a file")
    elif os.path.isdir(file_path):
        print("This is a Directory")
else:
    print("It doesn't exists")
