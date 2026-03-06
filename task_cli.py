import argparse
import void

def main():
    # build main parser
    parser = argparse.ArgumentParser(
        prog="task-cli", 
        description="a simple cli tool about task tracker"
    )
    
    # build subparser
    subparsers = parser.add_subparsers(dest="command", help="可用的指令")
    # make sure user should input subparser
    subparsers.required = True 

    # add
    parser_add = subparsers.add_parser("add", help="新增一個新任務")
    parser_add.add_argument("description", type=str, help="任務的描述內容")

    # update
    parser_update = subparsers.add_parser("update", help="更新現有任務")
    parser_update.add_argument("id", type=int, help="要更新的任務 ID")
    parser_update.add_argument("description", type=str, help="新的任務描述內容")

    # delete
    parser_delete = subparsers.add_parser("delete", help="刪除現有任務")
    parser_delete.add_argument("id", type=int, help="要刪除的任務 ID")

    # mark-in-progress
    parser_mark_ip = subparsers.add_parser("mark-in-progress", help="將任務標記為進行中")
    parser_mark_ip.add_argument("id", type=int, help="任務 ID")

    # mark-done
    parser_mark_done = subparsers.add_parser("mark-done", help="將任務標記為已完成")
    parser_mark_done.add_argument("id", type=int, help="任務 ID")

    # list
    parser_list = subparsers.add_parser("list", help="列出所有任務")
    # Use `nargs="?"` to make `status` an optional parameter, and use `choices` to restrict input to specific strings.
    parser_list.add_argument(
        "status", 
        nargs="?", 
        choices=["done", "todo", "in-progress"], 
        help="依照狀態過濾任務 (選填)"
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