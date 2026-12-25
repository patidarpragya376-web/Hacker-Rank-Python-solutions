#1. problem : say "Hello World!" with python
my_string="Hello, World!"
print(my_string)

# 2. conditional loop
n=int(input())
if n%2!=0:
    print("Weird")
elif n%2==0 and 2<=n<=5:
    print("Not Weird")
elif n%2==0 and 6<=n<=20:
    print("Weird")
else:
    print("Not Weird")            

# 3.airthematic operator
a=int(input())
b=int(input())
sum=a+b
print(sum)

difference=a-b
print(difference)

product=a*b
print(product)

# 4.loop
n=int(input())
for i in range(n):
    if i<n:
        print(i*i)


# 5. print funnction
n=int(input())
for i in range(1,n+1):
    print(i,end="")

# 6.list comprehesion
x=int(input())
y=int(input())
z=int(input())
n=int(input())
result=[[i,j,k]
    for i in range(x+1)
    for j in range(y+1)
    for k in range(z+1)
    if i+j+k !=n]
print(result)    
    

