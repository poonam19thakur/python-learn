print("=======😊==========⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇==========😊=======")
print("➡➡➡➡➡➡➡➡ HOMEWORK COMPLETION TRACKER ⬅⬅⬅⬅⬅⬅⬅⬅")
print("=======😊==========⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇==========😊=======")

total_homework = 4
completedTask = 0
task_num = 1

while task_num <= total_homework:
    if task_num == 1:
        next_task = "Do your science work."
    elif task_num == 2:
        next_task = "Do your Hindi work."
    elif task_num == 3:
        next_task = "Do your Maths work."
    else:
        next_task = "Do your English work."
    print("Next Task:", next_task)

    task_completed = input("You completed task? (yes|no): ")
    if task_completed == "yes":
        completedTask += 1
        task_num += 1
        print("Great job, Homework completed😀😀")
    else:
        print("Ok!! Finish it and check again.")

    print("Tasks remaining:", total_homework - completedTask)

test_value = 0
safety_counter = 0  

while test_value <= 0:
    safety_counter += 1
    if safety_counter == 3:
        print("Breaking out of loop.")
        break

print("➡➡➡➡➡➡➡➡ Summary ⬅⬅⬅⬅⬅⬅⬅⬅")
print("Tasks assigned today:", total_homework)
print("Tasks completed:", completedTask)
print("===✨=================😊=================✨====")
print(" =========== Thanks for choosing us!! ==========")
print("===✨=================😊=================✨====")