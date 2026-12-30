try:
    price = float(input("Enter the Prize:"))
    quantity = int(input("Enter the Quantity:"))
    total = price*quantity
    print(f"Total Amount : {total}")

except ValueError:
    print("Error: PLease enter valid numbers for price and quantity.")
except Exception as err:
    print(f"Unexpected Error : {err}")

finally:
    print("The Online Shopping Process is Completed")