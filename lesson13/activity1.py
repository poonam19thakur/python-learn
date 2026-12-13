print("Half pyramid pattern of stars⭐")
n = int(input("Enter the number of rows: "))

for i in range(1,n + 1):
    for a in range(i):
        print("*",end=" ")
    print()

