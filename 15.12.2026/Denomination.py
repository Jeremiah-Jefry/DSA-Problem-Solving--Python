Amount = int(input("Enter the Amount:"))

n500 = Amount//500
Amount = Amount%500

n200 = Amount//200
Amount = Amount%200

n100 = Amount//100
Amount = Amount%100

n50 = Amount//50
Amount = Amount%50

n20 = Amount//20
Amount = Amount%20

n10 = Amount//10
remaining = Amount%10

print(f"500 notes: {n500}")
print(f"200 notes: {n200}")
print(f"100 notes: {n100}")
print(f"50 notes: {n50}")
print(f"20 notes: {n20}")
print(f"10 notes: {n10}")
print(f"Remaining amount: {remaining}")