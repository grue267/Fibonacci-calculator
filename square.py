fibonacci=[]
a=1
b=1
temp=None
nth=int(input())
permnth=nth
while nth>0:
    temp=a+b
    fibonacci.append(a)
    a=b
    b=temp
    nth -= 1
print(fibonacci[permnth-1])
    