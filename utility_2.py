line= 'Hello World Hello USA Hello Nepal'
words = line.split(' ')
print(words)
count_words = count_occurances(words)
print(count_words)

numbers = [1,2,2,3,4,4,5] #remove the duplicates and preserving the order
expected_output = [1,2,3,4,5]

seen = set()
not.repeating=[]
for n in numbers:#O(n)
    if n not in seen: #0(1)
        seen.add(n) #O(1)
        not_repeating.append(n) #0(1)
print(not_repeating)
# Overall O(1), Space complexiety O(n)


not.repeating=[]
for n in numbers:#O(n)
    if n not in not_repeating: #0(n)

        not_repeating.append(n) #0(1)
print(not_repeating)
# Overall 0(n^2), Space complexiety O(n)

# target 6
num = [1,2,3,4,5]
target = 6
# Sum of 2 numbers from this list sum to the target
for n in num: # O(n)
    for b in num: #O(n)
        if n + b == target and != b: #0(1)
            print(n,b)
#Overall O(n^2)

pairs= []
seen = set()
for n in num: #1,2,3   #O(n)
    diff = target - n #diff=3, diff=2, diff=1
    if diff in seen: #false, false, true #O(1)
        pairs.append((diff, n)) #pairs + [(1,3)] #O(1)
    seen.add(n)# seen={1,2} #O(1)
print(pairs)
#Overall O(n), Space complexity O(n)
#optimized data sstructure will add some space complexity.

s1 = 'listen'
s2 = 'silent'
s1 ='abc'
s2= 'bca'

print(sorted(s1) == sorted(s2))
#Sorted complexity = O(n log(n))
# Which one is Faster O(1) --> O(login(o)) --> )(n log(n)) ---> O(n^2)

#Questio 1
Input: ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]

out={}
for ana in Input:
    key = sorted(ana)
    key =''.join(key)
    if key not in out:
        out[key] = [ana]
    else:
        out[key].append(ana)
print(out.values())

list1 = ['a','b','c']
list2= [1,2,3]
output ={'a':1, 'b':2, 'c':3}

d={}
for i in range(len(list1)):
    key = list[i]
    value = list2[i]
    d[key]= value
print(d)






