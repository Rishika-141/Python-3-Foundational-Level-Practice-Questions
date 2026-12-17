# Problem - 1
# Find all prime numbers lesser than the entered number

# 1st Method 

number = int(input('Enter the number: '))
if(number >= 2):
    print(2, end = ' ')
for num in range(3, number):
    isprime = False
    for div in range(2, num):
        if(num % div == 0):
            isprime = False
            break
        else:
            isprime = True 

    if isprime:
        print(num, end = ' ')

# 2nd Method to solve the first problem 

number = int(input("Enter the number: "))

if(number > 2):
    for i in range(2, number):
        for j in range(1, i+1):
            if (i % j == 0) and j != 1 and j != i:
                break
        else:
            print(i)
else:
    print('No Output')

# Problem - 2
# Find the total profit/loss of each trader working in a trading firm 
# Information regarding number of traders and number of transactions is unknown

employee_id = input("Enter the Employee ID: ")
while(employee_id != '-1'):
    amount = int(input("Enter the Amount: "))
    profit_loss = 0
    while(amount != 0):
        profit_loss += amount 
        amount = int(input("Enter the Amount: "))
    print(f'The profit/loss made by the {employee_id} is {profit_loss}')
    employee_id = input('\nEnter the Employee ID: ')

# Problem 3 
# Find the day wise total rainfall for the entered duration of time
# e.g. week, month, etc

daynumber = int(input("Enter the number of the Day: "))
while(daynumber != 0 and daynumber <= 7):
    rainfall_amount = int(input("Enter the Rainfall Amount in a Day: "))
    totalrainfall = 0
    while(rainfall_amount != -1):
        totalrainfall += rainfall_amount
        rainfall_amount = int(input("Enter the Rainfall Amount in a Day: "))
    print(f'The total rainfall happened at day {daynumber} is {totalrainfall}')
    daynumber = int(input("\nEnter the number of the Day: "))

# Problem 4 
# Find the length of longest word from the set of words entered by the user

word = input("Enter the word: ")
maxLength = 0
while(word != '-1'):
    count = 0
    for letter in word:
        count += 1
    if count >= maxLength:
        maxLength = count 
    word = input("Enter the word: ")
print(f'The length of the longest word is {maxLength}')


# Some Repeated or Non - Repeated Questions over For Loop

# Find the factorial of the given number

integer = int(input("Enter the number: "))
factorial = 1
for number in range(integer, 1, -1):
    factorial *= number
print(f'The factorial of the {integer} is {factorial}')


# Print the multiplication table of the given number

number = int(input("Enter the number: "))

print(f'The multiplication table of {number} is: ')

for num in range(1, 11):
    print(f'{number} x {num} = {number * num}')


# Find whether the given number is prime or not

number = int(input("Enter the number: "))
isprime = True
for fact in range(2, number):
    if number % fact == 0:
        isprime = False
        break

if isprime:
    print(f'The number {number} is Prime')
else:
    print(f'The number {number} is Not Prime')


# Find all positive numbers divisible by 3 or 5 which are smaller
# than the given number 

number = int(input("Enter the number: "))
for num in range(1, number):
    if num % 3 == 0 or num % 5 == 0:
        print(num, end=' ')


# Find all factors of the given number 

number = int(input("Enter the number: "))

print(f'The factors of the given number are:')
for factors in range(1, number):
    if number % factors == 0:
        print(factors)
        