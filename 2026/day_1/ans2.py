from  collections import Counter

my_list=[]
top_3=[]
with open('input.txt','r',encoding='UTF-8') as file:
    for line in file:
      my_list.append(int(line))
    top_3=Counter(my_list).most_common()[:-4:-1]
res=1
for i in top_3:
    res*=i[0]
print(res)
