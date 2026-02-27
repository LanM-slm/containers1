#n = int(input('Enter a count of numbers:  '))
#m = []
#for numbers in range(n):
#     numbers = int(input('Enter a number: '))
#     m.append(numbers)
#
#print(max(m))


#n = int(input('Enter a number: '))
#a, b = 1, 1
#m = []
#
#for _ in range(n):
#          a, b = b, a + b
#          m.append(b)
#
#print(m)


#word = input('Enter a sentence: ').lower()
#m = []
#
#if not word.isalpha():
#    print('Enter only words or letters: ')
#
#for el in word:
#    if el != ' ':
#        m.append(el)
#
#print(m)


#m = []
#
#while True:
#    num = (input('Enter a number or (stop) to break: '))
#
#    if num == 'stop':
#        break
#
#    if num.isdigit():
#        m.append(int(num))
#    else:
#        print('Enter only numbers: ')
#
#m.sort()
#print(m)


#m = []
#word = input('Enter a sentence: ').lower()
#word1 = word.split()
#
#for el in word1:
#    m.append(len(el))
#
#print(m)


#m = [x**2 for x in range(1, 11)]
#print(m)


#m = []
#
#for el in range(100, 1000):
#    for j in str(el):
#        if int(j) % 10 in range(0, 10, 2):
#            m.append(el)
#
#print(m)


#m = []
#
#for el in range(100, 1000):
#    count = 0
#    for j in str(el):
#        count += int(j)
#        if count > 10:
#            m.append(el)
#        
#print(m)


#n = int(input('Enter a number: '))
#m = int(input('Enter a number: '))
#
#for el in range(n,  m):
#    if el % 15 == 0:
#        print('FizzBuzz')
#    elif el % 5 == 0:
#        print('Fizz')
#    elif el % 3 == 0:
#        print('Buzz')


#word = input('Enter a sentence: ').lower()
#word1 = word.split()
#count = 0
#name = ''
#
#for el in word1:
#    if len(el) > count:
#        count = len(el)
#        name = el
#
#print(name)
































    
















