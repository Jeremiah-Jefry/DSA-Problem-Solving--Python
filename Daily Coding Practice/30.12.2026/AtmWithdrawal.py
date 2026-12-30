try:
    balance = float(input("Enter the Balance Amount:"))
    amount = float(input("Enter the Withdrawal Amount:"))

    if amount<0:
        raise ValueError("Withdrawal Amount Cannot be Negative,")
    
    if amount>balance:
        print("Insufficient Balance.")
    else:
        balance -=amount
        print(f"Withdrawal Successful! Remaining Balance : {balance}")

except ValueError as err:
    print(f"Error: {err}")