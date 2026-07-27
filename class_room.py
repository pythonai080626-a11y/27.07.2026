
'''
1
input number of students of the class
create a for loop which run from 1..number-of-students
  in a while loop, input grade, until 0<=grade<=100
  you need to save the max grade, the min grade, and sum grade
after the loop print the max grade, the min grade and the avg
'''

max_grade = -1
min_grade = 101
sum_grade = 0
num_students = int(input('number of students: '))
for i in range(num_students):
    grade = int(input('grade?'))
    while grade < 0 or grade > 100:  # while the grade is not valid
        print('Illegal grade, must be between 0-100')
        grade = int(input('grade?'))

    if grade >= max_grade:
        max_grade = grade
    if grade <= min_grade:
        min_grade = grade
    sum_grade += grade

print(f'max grade: {max_grade}')
print('max grade:', max_grade)
print(f'min grade: {min_grade}')
print(f'avg grade: {sum_grade / num_students}')

a = 1
b = 2
c = 3
# 1 + 2 = 3
print(a, '+', b, '=', c)
print(f'{a} + {b} = {c}')
'''
2
input numbers until got -999
print the sum of numbers
[None]
'''
sum_num = None
max_number = None

while True:
    num = input('number?')
    if num == 'exit':
        break
    num = int(num)
    if max_number is None or num > max_number:
        max_number = num
    if sum_num is None:
        sum_num = num
    else:
        sum_num += num

print('sum=', sum_num)
print('max=', max_number)

'''
input numbers from user until 0 was given
print the max even (zugi) number  % 2 == 0 ?
print the max odd (e-zugi) number % 2 == 1 ?
for empty group print None
0
zugi None
e-zugi None

 8 12 4 0 
zugi 12
e-zugi None

4 8 -5 -7 30
zugi 30
e-zugi -5
 '''

max_even = None  # Zugi
max_odd = None  # e-Zugi

while True:
    num = int(input('number [0 to exit]?'))
    if num == 0:
        break
    if num % 2 == 0:
        if max_even is None or num > max_even:
            max_even = num
    if num % 2 == 1:
        if max_odd is None or num > max_odd:
            max_odd = num

print(f'max even: {max_even}')
print(f'max odd: {max_odd}')
