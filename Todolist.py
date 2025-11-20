# 1- add task
# 2- Remove Task
# 3- Get task Status
# 4- Get all tasks
# 5- Filtering Tasks
# Task Contain "id-status-title-description"

def add_task():
    pass


def remove_task():
    pass

def get_task_status():
    pass

def get_all_tasks():
    pass

def Filtering_tasks():
    pass

Message = """ 1- Add task
 2- Remove Task
 3- Get Task Status
 4- Get All Tasks
 5- Filtering Tasks
 6- Quit
"""
print(Message)

tasks=[]

while True:
    print(Message)
    choose = input("Please Select your Choice:")
    if choose == "1":
        add_task()
    elif choose == "2":
        remove_task()
    elif choose == "3":
        get_task_status()
    elif choose == "4":
         get_all_tasks()
    elif choose == "5":
        Filtering_tasks()
    elif choose == "6":
        break
    else :
        print( "your input is invalid")                