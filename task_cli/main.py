import argparse
from task_cli import void

def main():
    # build main parser
    parser = argparse.ArgumentParser(
        prog="task-cli", 
        description="a simple cli tool about task tracker"
    )
    
    # build subparser
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    # make sure user should input subparser
    subparsers.required = True 

    # add
    parser_add = subparsers.add_parser("add", help="Add a new task")
    parser_add.add_argument("description", type=str, help="The description of the task")

    # update
    parser_update = subparsers.add_parser("update", help="Update task")
    parser_update.add_argument("id", type=int, help="ID which update task's")
    parser_update.add_argument("description", type=str, help="New task's description")

    # delete
    parser_delete = subparsers.add_parser("delete", help="Delete task")
    parser_delete.add_argument("id", type=int, help="ID which delete task's")

    # mark-in-progress
    parser_mark_ip = subparsers.add_parser("mark-in-progress", help="Mark the task as in-progress")
    parser_mark_ip.add_argument("id", type=int, help="task ID")

    # mark-done
    parser_mark_done = subparsers.add_parser("mark-done", help="Mark the task as done")
    parser_mark_done.add_argument("id", type=int, help="task ID")

    # list
    parser_list = subparsers.add_parser("list", help="List all tasks")
    # Use `nargs="?"` to make `status` an optional parameter, and use `choices` to restrict input to specific strings.
    parser_list.add_argument(
        "status", 
        nargs="?", 
        choices=["done", "todo", "in-progress"], 
        help="Filter tasks by status (optional)"
    )

    # get patameter
    args = parser.parse_args()

    if args.command == "add":
        id = void.addNewTask(args.description)
        print(f'Task added successfully (ID: {id})')
        
    elif args.command == "update":
        return_code = void.updateTask(args.id, args.description)
        if return_code == 0:
            print(f"Task {args.id} updated with description: '{args.description}'")
        else:
            print("Can't find the id")
        
    elif args.command == "delete":
        return_code = void.deleteTask(args.id)
        if return_code == 0:
            print(f"Task {args.id} deleted successfully.")
        else:
            print("Can't find the id")
        
    elif args.command == "mark-in-progress":
        return_code = void.markInProgress(args.id)
        if return_code == 0:
            print(f"Task {args.id} marked as in-progress.")
        else:
            print("Can't find the id")
        
    elif args.command == "mark-done":
        return_code = void.markDone(args.id)
        if return_code == 0:
            print(f"Task {args.id} marked as done.")
        else:
            print("Can't find the id")
        
    elif args.command == "list":
        if args.status:
            void.printList(args.status)
            print(f"Listing tasks with status: {args.status}")
        else:
            void.printList()
            print("Listing all tasks")

if __name__ == "__main__":
    main()