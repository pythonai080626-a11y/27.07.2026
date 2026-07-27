
# what if I want to produce a random number?

import random

help(random.randint)
x = random.randint(10, 20)
print(x)

random.seed(42)

# print 10 random numbers between 1-5
                     # 1 2 3 4 5 6 7 8 9 10
for _ in range(50):  # 0 1 2 3 4 5 6 7 8 9
    num = random.randint(1, 36)
    print(num, end=' ')
print()
# print('1 1 3 2 2 2 1 5 1 5 4 1 1 1 2 2 5 5 1 5 2 5 4 2 4 5 3 1 2 4 3 3 2 2 3 1 1 4 1 3 3 5 3 1 4 5 1 4 1 5')
# print('2 1 5 4 4 3 2 9 2 10 7 1 1 2 4 4 9 10 1 9 4 9 7 4 8 10 5 1 3 7 6 5 3 4 6 2 2 7 2 6 6 10 5 1 8 9 2 7 2 9 ')
print('8 2 18 16 15 9 7 35 6 28 3 2 6 14 15 33 2 36 13 35 27 15 29 18 1 11 28 22 18 10 14 22 7 6 25 7 23 23 17 3 30 35 8 25 6 36 19 24 13 5 ')

help(random.random)
float_rnd = random.random()
print(float_rnd)  # 0-0.999999

# random between choices: [1, 3, 5, None, -2, 7]
for _ in range(10):
  print(random.choice([1, 3, 5, None, -2, 7, "hello"]), end = " ")
print()
print()

# took all numbers from this range: for _ in range(3, 30 + 3, 3)  [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
# identical to random.choice([3, 6, 9, 12, 15, 18, 21, 24, 27, 30])
print(random.randrange(3, 30 + 3, 3))

# no repetition - 1 times each number
print(random.sample( range(1, 10 + 1), 10))