try:
    num = [1,2,3,4,5]
    index = int(input("Enter Index:"))
    print(num[index])
except IndexError as e:
    print("Invalid Index",e)
except ValueError:
    print("Invalid input",)