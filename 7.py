
m=[2,3,4,5,6]
total=0

for num in m:    
    total=total+num   # to find the sum of the list by using the for loop
    print(total)

list=["mango","grapes","banana","orange","apple"]
duble_list=[]

for fruites in list:
    duble_list.append(fruites*2)   # to find the double of the list by using the for loop and append
    print(duble_list)


students=["muttu","mallu","basu","shivu"]
marks=[90,80,70,60]
for index, student in enumerate(students):
    print(f"{student} has marks {marks[index]}")


list1=[2,4,6,9,10]

for num in list1:
    if num%2==0:
        print(F"number is even {num}")
    else:
        print(f"number is odd {num}")


#list comprehension
num=[1,2,3,4,6,7,8,9,11]    
dl=[num*2 for num in num]   # to find the double of the list by using the list comprehension
print(dl)

# one more exmple
numbers=[10,20,30,40,50]
squared_numbers=[num**2 for num in numbers]  # to find the square of the list by using the list comprehension
print(squared_numbers)

l=[x for x in range(1,11)]
print(l)
edl=[num*2 for num in range (1,11) if num%2==0]  # to find the double of the even numbers by using the list
odl=[num*2 for num in range (1,11) if num%2!=0]  # to find the duble of the odd numbers by using the list
print(edl)
print(odl)

foods = ["Dosa", "Idli", "Vada", "Bisibelebath"]

for food in foods:
    print(f"I like {food}")

    student_marks = {"Anand": 85, "Geetha": 90, "Kumar": 78}

for student, marks in student_marks.items():
    print(f"{student} scored {marks} marks")


    city_population = {
    "Bengaluru": 84,
    "Mysuru": 11,
    "Hubballi": 9,
    "Mangaluru": 5
}
large_cities = {city: population for city, population in city_population.items() if population > 10}
print(large_cities)


sentence = "I love coding in Python"
words = sentence.split()
print(words)
