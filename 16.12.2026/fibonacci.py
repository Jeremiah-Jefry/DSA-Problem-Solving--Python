num = int(input("Enter the number of terms:"))
first = 0
second = 1
for i in range(num) :
    print(first,end =" ")
    
    # next_num = first + second
    # first = second 
    # second = next_num

    first , second = second , first+second    