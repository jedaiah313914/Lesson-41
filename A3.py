def computepower(x,y):
    result = 1
    while (y > 0):
        
        if (y % 2 == 0):
            x *= x
            y>>=1
        else:
            result *= x
            y -= 1
    return result

x = int(input("Enter a number: "))
y = int(input("Enter the power: "))
print(f"{x} raised to the power of {y} is {computepower(x, y)}.")