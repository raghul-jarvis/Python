a=int(input("Tamil"))
b=int(input("English"))
c=int(input("Maths"))
d=int(input("Science"))
e=int(input("Social"))
f=(a+b+c+d+e/5)
print(f)
if(f<35):
    print("Additional class is required")
else:
    print("You are good to go")
