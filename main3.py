def computePower(x, y):
    result = 1
    while y>0:
        if(y%2==0):
            x=x*x
            y>>=1
        else:
            result = result - 1
            y = y - 1
    return result
x = int(input("Enter the value of x:"))
y = int(input("Enter the value of y:"))
print("Total",(computePower(x, y)))