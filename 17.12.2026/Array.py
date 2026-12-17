size = int(input("Enter the Array Size: "))

arr = []
Odd_sum = 0
Even_sum = 0

print(f"Enter the {size} Elements:")
for i in range(size):
    num = int(input())
    arr.append(num)

for num in arr:
    if num %2==0:
        Odd_sum+=num
    else:
        Even_sum+=num
    
print(f"The Array is {arr}")
print(f"THe Sum Of Odd Values : {Odd_sum}")
print(f"THe Sum Of Even Values : {Even_sum}")