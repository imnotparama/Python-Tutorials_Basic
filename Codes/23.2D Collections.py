# Numpad project

num_pad = ((1,2,3,),
           (4,5,6),
           (7,8,9),
           ("*",0,"#"))

for row in num_pad:
    for num in row:
        print(num, end=" ")
    print()

#Vendor machine program

prod = (("Apple","Banana","Orange"),
        ("Beetroot","Carrot","Cabbage"),
        ("Chicken","Fish","Mutton"))



print(prod[0][1])

for grocery in prod:
    for item in grocery:
        print(item,end=" ")
        print()