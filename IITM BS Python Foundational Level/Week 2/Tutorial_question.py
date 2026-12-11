#Tutorial Questions
#1 - Find whether the given number is even or odd

number = int(input())

if number % 2 == 0:
    print(f'{number} is Even')
else:
    print(f'{number} is Odd')


#2 - Find whether the given number ends with 0 and 5 or any other number

num = int(input())

if num % 5 == 0:
    if num % 10 == 0:
        print(0)
    else:
        print(5)
else:
    print('Other')


#3 - Find the grade of the student based on the given marks from 0 to 100

# A >= 90
# B >= 80 and < 90
# C >= 70 and < 80
# D >= 60 and < 70
# E < 60

marks = int(input("Enter the marks: "))

if marks <= 100 and marks >= 90:
    print('A')
elif marks >= 80 and marks < 90:
    print('B')
elif marks >= 70 and marks < 80:
    print('C')
elif marks >= 60 and marks < 70:
    print('D')
elif marks >= 0 and marks < 60:
    print('E')
else:
    print('Invalid Input')

#4 - Convert the given flowchart into the code

print("Travel from City A to City B")

Time = int(input('Enter time: '))
Longer = int(input('Define Longer: '))

if(Time >= Longer):
    Price = int(input('Enter the Price: '))
    Higher = int(input('Define Higher: '))
    if(Price >= Higher):
        print('Travelled from Train')
    else:
        print('Travelled from Coach')
else:
    Price = int(input('Enter the Price: '))
    Higher = int(input('Define Higher: '))
    if(Price >= Higher):
        print('Travelled from Daytime Flight')
    else:
        print('Travelled from Red Eye Flight')

print('Arrive to City B')