import json
import datetime
import random
import os

json_file = 'taskslist.json'
acutal_ids = []
task_names = []
task_dates = []

edited_name = []
task_list = []

json_lines = []
def auto_create():
    content = [{
    }]
    create_json(content)

def load_json():
    try : 
        with open(json_file , 'r') as file : 
            content = json.load(file)
        return content
    except FileNotFoundError: 
        auto_create()
        return print("Error : FILE DOESNT EXIST")
    
def create_json(cotent):
    try : 
        with open( json_file, 'w') as file:
            json.dump(cotent, file, indent=4)
    except FileNotFoundError:
        return print("Error : FILE DOESNT EXIST")


def update_json(content):
    try : 
        with open(json_file, 'r+') as file:
            json.load(file)
            json.dump(content, file,indent=4)
    except FileNotFoundError: 
        return print("Error : FILE DOESNT EXIST")





def create_random_id(): 
    data_ids = load_json()
    if data_ids is not None:
        for idtask in data_ids:
            if 'taskid' in idtask:
                existing_ids = int(idtask['taskid'])
                acutal_ids.append(existing_ids)

    while True:
        taskid = random.randint(10000000000, 70000000000)
        if taskid in acutal_ids:
            print("ID already exist")
        else :
            acutal_ids.append(taskid)
            # print(f"Existing Ids LIST {acutal_ids}")
            return taskid


def add_task(taskid, taskname, taskdate):
    print(f"Adding task: {taskname}")
    data = load_json()
    if data is None : 
        auto_create()
    else :
        task_json = {
            "taskid" : f"{taskid}",
            "taskname" : f"{taskname}",
            "taskdate" : f"{taskdate}"
        }
        data.append(task_json)
        create_json(data)
        print("--------------------")
        print(f"Task created succefully !")
    

def edit_task() : 
    os.system('cls' if os.name == 'nt' else 'clear') 
    helper_listing()
    print("--------------------")
    print(f"Choose a task number !")
    user_input = input(f"> :")
    linetask = task_list[int(user_input)]

    content = load_json()

    for line in content : 
        if line == linetask: 
            os.system('cls' if os.name == 'nt' else 'clear') 
            
            print("--------------------")
            print(f"Task : {line['taskname']} - ({line['taskdate']})")
            print("--------------------")
            print(f"1 - Change the Task Name ?")
            print(f"2 - Change the Task Date ?")
            print("--------------------")
            user_input2 = int(input(f"> : "))
            if user_input2 == 1 :
                print("--------------------")
                print(f"The new task name !")
                new_name = input(f"> :")
                line['taskname'] = new_name
                
            elif user_input2 == 2 : 
                print("--------------------")
                print(f"The new task date !")
                new_date = input(f"> :")
                line['taskdate'] = new_date

    
    create_json(content)
    task_names.clear()
    task_dates.clear()




def rm_task():
    print(f"Choose a task number !")
    user_input = input(f"> :")
    linetask = task_list[int(user_input)]
    print(linetask)
    with open(json_file, 'r') as file :
        content = json.load(file)
        for line in content:
            if not line == linetask :
                json_lines.append(line)
    
    with open(json_file, 'w') as file :
        # print(json_lines[0])
        json.dump(json_lines, file, indent=4)
            
  
            


def list_task():
    try : 
        content = load_json()
    except IOError : 
        return print("ُError : Cant load the json")
    
    if content is None:  
        auto_create()
        return print("Tasks broken or not found")
    
    for taskinfo in content:
        if 'taskname' and 'taskdate' not in taskinfo:
            continue
        else: 
            taskname = taskinfo['taskname']
            taskdate = taskinfo['taskdate']
            task_names.append(taskname)
            task_dates.append(taskdate)
            task_list.append(taskinfo)
            


    

def helper_listing():
    print("╭----------------------------------╮")
    print("¦* Welcome to the TO-DO list CLI ! ¦") 
    print("╰----------------------------------╯")

    print("╭---------------------------------------------------╮")
    print("¦                      Tasks:                       ¦")
    print("¦---------------------------------------------------¦")
    list_task()
    for number,( taskname , taskdate) in enumerate(zip(task_names , task_dates)):
        print(f"¦---> {number} ¦ {taskname:<25} - ({taskdate:<12})¦")
    print(f"╰---------------------------------------------------╯")
   
def helper_tool():
    print("╭-------------------------╮")
    print("¦ ╭---------------------╮ ¦")
    print("¦ ¦ 1 - Add a task ?    ¦ ¦")
    print("¦ ¦ 2 - Edit a task ?   ¦ ¦")
    print("¦ ¦ 3 - Remove a task ? ¦ ¦")
    print("¦ ╰---------------------╯ ¦")
    print("╰-------------------------╯ ")


def dashboard():
    
    while True: 
        helper_listing()
        helper_tool()
        task_names.clear()
        task_dates.clear()
        
        try:
            userinput = int(input(f"> : "))
        except ValueError: 
            print("Invalid option! Choose 1, 2, or 3")
            continue


        match userinput :
            case 1 :
                os.system('cls' if os.name == 'nt' else 'clear') 
                print("--------------------")
                taskname = str(input(f"Task Name > :"))
                taskdate = str(input(f"Task Date > : "))
                taskid = create_random_id()
                add_task(taskid ,taskname, taskdate)
                print("--------------------")
                print(f"Press any key to go back ?")
                os.system('cls' if os.name == 'nt' else 'clear') 

            
            case 2:
                print("--------------------")
                edit_task()
                task_list.clear()

                print(f"Press any key to go back ?")
                os.system('cls' if os.name == 'nt' else 'clear') 

            
            case 3:
                print("--------------------")
                rm_task()
                task_list.clear()
                json_lines.clear()
                print(f"Press any key to go back ?")
                os.system('cls' if os.name == 'nt' else 'clear') 
            
            case _:
                print("Invalid option! Choose 1, 2, or 3")

        


dashboard()