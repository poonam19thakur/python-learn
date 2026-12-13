row = int(input("Enter the number of rows: "))
n = 1

for i in range(1,row + 1):
    for a in range(1, i + 1):
        print(n,end=" ")
        n += 1
    print()
