total_chores = int(input("Total chores: "))
original_chores = total_chores

print(f"You have {original_chores}","chores to finish today.")

completedCount = 0
choreNum = 1

while choreNum <= total_chores:
    if choreNum == 1: next_chore = 'Make your bed.'
    elif choreNum == 2: next_chore = "Feed the pet."
    elif choreNum == 3: next_chore = "Take out the trash"
    else: next_chore = "Wash the dishes."

    answer = input(f"Have you finished{next_chore}?(yes|no): ")

    if answer == "yes":
        completedCount += 1
        choreNum += 1
        print("Great job chore completed")
    else:
        print("Ok!! Finish it and check again.")

    print("Chores remaining",total_chores - completedCount)
    print()

print('All chores complete.')
print("Grest work finishing your entire checklist today!!")

# print("Now lets safely peek at an infinite loop...")
# while completedCount <= total_chores:
#     print("Not done")

print("CHORES CHECKLIST SUMMARY")
print("Chores assigned today:",original_chores)
print("Chores completed;",completedCount)