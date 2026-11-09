import json
import argparse

#reads tasks.json and returns a list
def load_tasks():                   # Reading JSON =>retrieving JSON data from a file or string and converting it into Python objects like dictionaries or lists (deserialization)
    try:
        with open("tasks.json","r") as file:
            data = json.load(file)
        return data
    except FileNotFoundError:
        return []

#writes the list to tasks.json
def save_tasks(tasks):              #converting Python objects like dictionaries into JSON format and saving them to a file (serialization)
    with open("tasks.json","w") as file:
        json.dump(tasks,file,indent=4)

def add_task(tasks,title):
    new_dict = {
        "id" : max((task["id"] for task in tasks),default=0) + 1,
        "title" : title,
        "done" : False
    }
    tasks.append(new_dict)
    return tasks

def complete_task(tasks,task_id):
    for t in tasks:
        if t["id"]==task_id:
            t["done"] = True
            break
    return tasks 

def delete_task(tasks,task_id):
    new_list = []
    for t in tasks:
        if t["id"] != task_id:
            new_list.append(t)
    return new_list

def find_task(tasks,task_id):
    for t in tasks:
        if t["id"] == task_id:
            return t
    return None

def main():
    parser = argparse.ArgumentParser(description="My To-Do CLI")
    subparsers = parser.add_subparsers(dest="command",help="Available commands")

    parser_add = subparsers.add_parser("add",help="Add a new task")
    parser_add.add_argument("title",type=str,help="The title of the task")

    parser_complete = subparsers.add_parser("complete",help="mark a task as done")
    parser_complete.add_argument("id",type=int,help="ID of the task to complete")

    parser_delete = subparsers.add_parser("delete",help="delete a task")
    parser_delete.add_argument("id",type=int,help="ID of the task to delete")

    parser_list = subparsers.add_parser("list",help="list all task")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    tasks = load_tasks()

    if args.command == "add":
        tasks = add_task(tasks,args.title)
        save_tasks(tasks)
        print(f"Added task:{args.title}")
    
    elif args.command == "list":
        if not tasks:
            print("your to-do list is empty")
            return
        
        for t in tasks:
            status = "x" if t["done"] else " "
            print(f"[{status}] {t['id']}.{t['title']}")
    
    elif args.command == "complete":
        task = find_task(tasks,args.id)

        if task is None:
            print(f"error : no task found with ID {args.id}")
        else:
            tasks = complete_task(tasks,args.id)
            save_tasks(tasks)
            print(f"Task {args.id} marked as complete") 
    elif args.command == "delete":
        task = find_task(tasks,args.id)

        if task is None:
            print(f"error : no task found with ID {args.id}")
        else:
            tasks = delete_task(tasks,args.id)
            save_tasks(tasks)
            print(f"Task {args.id} deleted") 

if __name__ == "__main__":
    main()


# read & writing to json files
# list manipulation , ID generation , 
# CLI using argparse 