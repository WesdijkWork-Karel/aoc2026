import sys
import time

start = time.time()
cur_pos = "r"
positions = { "r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6 }
distance = 0

input = sys.stdin.read()

#first = []
#second = []
#third = []
#forth = []
#fifth = []
#sixt = []

#for c in input:
#    match(c):
#        case "r": first.append(c)
#        case "v": second.append(c)
#        case "b": third.append(c)
#        case "g": forth.append(c)
#        case "y": fifth.append(c)
#        case "o": sixt.append(c)

#sorted_input = first + second + third + forth + fifth + sixt

def sort_string(s):
    order = {'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5}
    return ''.join(sorted(s, key=lambda c: order[c]))

def step(distance, c, cur_pos):
    if c == cur_pos:
        distance += 6
    elif(positions[c] < positions[cur_pos]):
        step_distance = 6 + positions[c] - positions[cur_pos]
        distance += step_distance
    else:
        step_distance = positions[c] - positions[cur_pos]
        distance += step_distance
    return (distance, c)

sorted_input = sort_string(input)

for c in sorted_input:
    distance, cur_pos = step(distance, c, cur_pos)

print(distance)
end = time.time()
print(end - start)