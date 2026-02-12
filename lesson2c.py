# dictionary is a collection of a key value pairs

person={
"firstname":"john",
"lastname":"muimi",
"age" :20,
"salary" :5000,
"favourite colors" :["red","blue","green","yellow"]

}
print(person)
# accessing an item on the dictionary
print(person["age"])
print(person["salary"])
print(person["firstname"])
print(person["lastname"])
print(person["favourite colors"])
# updating items from the dictionary
person["age"]=30
print(person)
person["salary"]=20000
print(person)
person["firstname"]="William"
print(person)
# adding an item on the dictionary
person["passport"]="ahkj543"
print(person)
person["ID No"]=312334784
print(person)
# deleting an item from the dictionary
del person["lastname"]
print(person)
del person["age"]
print(person)
del person["firstname"]
print(person)
person["name"]="Brian Gips"
print(person)
person["Hobbies"]="swimming, skating, playingfootball"
print(person)