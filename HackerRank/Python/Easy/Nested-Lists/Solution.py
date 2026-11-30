n = int(input())
arr=[]
for _ in range(n):
    name=input()
    score=float(input())
    arr.append([name,float(score)])
scores=[i[1] for i in arr]
scores=list(set(scores))
scores.sort()
lowst=scores[1]
names=[i[0] for i in arr if i[1]==lowst]
names.sort()
for name in names:
    print(name)
