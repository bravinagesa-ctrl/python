# list data structure
# X-ristic: ordered, indexes, duplicate, mutable/changeable
countries=["Kenya","Tanzania","Uganda","Rwanda"]
print(countries)
countries[0]="USA"
print(f"I come from {countries[0]}")
print(f"I come from {countries[1]}")

# tuple data structure
# X-ristic; ordered, indexes, unchangeable, noduplicate
fruits=("apple","banana","orange","mango","cherry")
print(fruits)
print(f"I lovie eating {fruits[0]}")

# set data structure
# X-ristic; unordered,unindexed, mutable
cars={"Volvo","BMW","Toyota","Mazda","Nissan","Mercedes","Subaru"}
print(cars)

# dict data structure
# X-ristic; keyvalue pair
students={"name":"John","age":28,"course":"reactjs"}
print(students)
print(f"Students name {students['name']}")
print(f"Students course {students['course']}")
print(f"Students age {students['age']}")