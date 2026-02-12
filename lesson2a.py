# lists are mutable
# represented using square brackets[]
cars=["Honda", "Subaru", "BMW", "Surf", "Toyota", "Nissan"]
print(cars)
print(cars[1])
print(cars[5])
print(cars[2])

# slicing
print(cars[1:3])
# slicing

print(cars[3:6])
print(cars[1:5])

print(cars[2:])
# adding items ina list-mutable
cars.append("RangeRover")
print(cars)
cars.append("Ferreri")
print(cars)
# inserting items at a specific index
cars.insert(2,"Lamborgini")
print(cars)
cars.insert(4,"Msamaria")
print(cars)