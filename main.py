num = int(input("Enter a number: "))

count1 = len(str(abs(num)))

count2 = 0
temp = abs(num)
if temp == 0:
    count2 = 1
else:
    while temp > 0:
        temp //= 10
        count2 += 1

print("Number of digits (Method 1):", count1)
print("Number of digits (Method 2):", count2)