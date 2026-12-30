if(False):
    print("yes")
else:
    print("no")


rcb="win"
if(rcb=="win"):
    print("cup is ours")
else:
    print("no cup")


rcb="lose"
if(rcb=="win"):
    print("cup is ours")
else:
    print("no cup")


meghna=input("lived or not:")
if(meghna=="died"):
    print("surya meets priya")
else:
    print("surya weds meghna")


income=int(input("enter ur income:"))
if(income>7500):
    print("Not eligible for scholarship")
else:
    print("scholarship available")


a=int(input("enter value:"))
if(a%3==0 and a%5==0):
    print("a is divisible by both 3 and 5")
else:
    print("not divisible")


num=int(input("enter value:"))
if(num%2==0):
    print("num is even")
else:
    print("num is odd")


mark=int(input("enter ur mark:"))
if(mark<35):
    print("fail")
elif(mark>=35 and mark<70):
    print("Average")
else:
    print("good")
    

# minicalci
a=int(input("enter a value:"))
b=int(input("enter b value:"))
operation=input("add/sub/mul/div:")
if(operation=="add"):
    print(a+b)
elif(operation=="sub"):
    print(a-b)
elif(operation=="mul"):
    print(a*b)
elif(operation=="div"):
    print(a/b)
else:
    print("invalid")