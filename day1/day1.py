from operator import itemgetter
import time
import sys

start = time.time()

numbers_list = []

# get list
for line in sys.stdin:
    number = int(line)
    numbers_list.append(number)

result = []
for item in set(numbers_list):
    result.append((item, numbers_list.count(item)))

a,b,c,*_,x,y,z = sorted(result, key=lambda tup: tup[1])
print(a[0]*b[0]*c[0], x[0]*y[0]*z[0])

end = time.time()
print(end - start)

