to_do_list=[]

def menu ():
    
    print("****WELCOME TO TASK MANEGMENT STIE******")
    
    while(True):
        print(    "       welcome in menue")
        print("Enter '1' Add a New Task")
        print("Enter '2' Update a New Task")
        print("Enter '3' Remove  a the  Task")
        print("Enter '4' Mark a Task is Complete " )      
        print("Enter '5' For Eixt from" )
        print("enter '6' for view the task")
        choice = input("Enter the number given in the manue")
        if choice == "1":
            add_task()
        elif choice == "2":
            update_task()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            mark_complete_task()
        elif choice =="5":
            for_exit()
        elif choice == "6":
            for_view()
        else:
            print("invalid number enter please enter correct number")
def add_task() :
    total_task = int(input("enter the number how many task you want to add"))
    for i in range(1,total_task+1):
        task = input(f"enter the task{i}=") 
        to_do_list.append({"task":task,"status":"pending"})
    print(f"today task are \n {to_do_list}")

def update_task():
    if len(to_do_list) ==0:
        print("NOt pending work to do go for add task")
    
    else:
        update_index= int(input("enter the number you want to update")) -1
        if 0<=update_index <len(to_do_list):
            update_valu = input("Enter the name of task you want to upadate")
            to_do_list[update_index]["task"] = update_valu 
            print(f"update task {update_valu}")
            print(f"today task are \n {to_do_list}")

        else:
            print("invalid task number")
def remove_task():
    if len(to_do_list) == 0:
        print("list is empty")
    else:
        search_index = int(input("enter the number of task you want to remove")) -1
        if 0<=search_index<len(to_do_list):
            remove_task = to_do_list.pop(search_index)
            print(f"task removed:{remove_task}")
        else:
            print("invalid index number")

def mark_complete_task():
    if len(to_do_list)== 0:
        print("list is empty first add task ")
    else:
        complete_index = int(input("enter the number of task you want to mark as complete")) -1
        if 0<=complete_index<len(to_do_list):
            to_do_list[complete_index]['status']='done'
            print(f"{to_do_list[complete_index]['task']}has been marks as done")
        else:
            print("invalid task number")

def for_exit():
    print ("exiting the application ")
    exit()

def for_view():
    print("your todo list ")
    if len(to_do_list)== 0:
        print("your list is empty please add any task")
    else:
        for index, task in enumerate(to_do_list):
            print(f"{index}:{task}\n")
        
menu()
