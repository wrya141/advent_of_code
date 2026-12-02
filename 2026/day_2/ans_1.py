
distance=0

ins='roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'
tra=''

with open('input.txt') as file:
    tra=file.read().strip()


i=0
for j in tra:
    i += 1
    distance += 1
    while ins[i%48]!=j:
        i+=1
        distance+=1
print(distance)
