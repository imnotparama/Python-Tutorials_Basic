#Dictionaries = a order of key:values Pair ordered and changeable . No duplicates

country = {"INDIA": "New Delhi",
           "USA" : "Washington D.C",
           "CHINA": "Beijing",
           "PAKISTAN":"Lahore"}

#print(dir(country))
#print(help(country))


#country.update({"GERMANY":"Berlin"})
#country.pop("CHINA")


#print(country)
#keys = country.keys()
#values = country.values()
#for key in keys:
#    print(key)
#print(value)
#for value in values:
#    print(value)
#items = country.items()
#for key, value in country.items():
#    print(f"{key}:{value}")


dic = input("Enter a country That you want to know the capital of it : ").upper()
ans =country.get(dic)

print(ans)