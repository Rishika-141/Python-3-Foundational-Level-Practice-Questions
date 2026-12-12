# Tutorial Questions on While Loop

#1 - Find the factorial of the given number

num = int(input('Enter the number: '))
integer = num 
factorial = 1
if num >= 0:
    while(integer > 0):
        factorial *= integer
        integer -= 1
    print(f'The factorial of the {num} is: {factorial}')
else:
    print('Not Defined')

#2 - Find the number of digits in the given number

n = int(input('Enter the number: '))
digits = 1
while(n > 9):
    n = n // 10
    digits += 1
print(digits)

#3 - Reverse the digits in the given number

numinput = int(input('Enter the number: '))
absnum = abs(numinput)
reverse = absnum % 10
absnum = absnum // 10
if(numinput >= 0):
    while(absnum > 0):
        reverse = (reverse * 10) + (absnum % 10)
        absnum //= 10
    print(f'The reverse is: {reverse}')
else:
    while(absnum > 0):
        reverse = (reverse * 10) + (absnum % 10)
        absnum //= 10
    print(f'The reverse is: {reverse - (2 * reverse)}')

#4 - Find whether the given number is pallindrome or not 

originalnum = int(input('Enter the number: '))
absNum = abs(originalnum)
reversenum = absNum % 10
absNum = absNum // 10
while(absNum > 0):
    r = absNum % 10
    reversenum = reversenum * 10 + r
    absNum //= 10

if(originalnum < 0):
    reversenum = reversenum - (2 * reversenum)

if originalnum == reversenum:
    print(f'The {originalnum} is Pallindrome')
else:
    print(f'The {originalnum} is not Pallindrome')