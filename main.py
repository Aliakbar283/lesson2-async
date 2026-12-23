from connection import * 
import asyncio

async def main():
    await create_table()
    while True:
        n = int(input("===Menu===\n1)Create task\n2)Viev Task\n3)Find task by id\n4)Update task\n5)Delete task\n0)Exit\nChouse one: "))
        match n:
            case 1:
                print("Create task!")
                title = input("Enter title your task: ")
                caption = input("Enter caption your task: ")
                status = await create_task(title, caption)
                if status == True:
                    print("Create task sucssecfull")
                else:
                    print("Error in create")

            case 2:
                print("Your tasks!")
                tasks = await show() 
                if tasks:
                    for task in tasks:
                        print(f"""
    Task id: {task['id']}
    Task title: {task['title']}
    Task caption: {task['caption']}    
    Task created at: {task['created_at']}
    Task status: {task['is_active']}       
                            """)
                else:
                    print("Tasks not found")

            case 3:
                print("Your tasks!")
                n = int(input("Enter id of task: "))
                tasks = await search_task(n)
                if tasks:
                    print(f"""
    Task id: {tasks['id']}
    Task title: {tasks['title']}
    Task caption: {tasks['caption']}    
    Task created at: {tasks['created_at']}
    Task status: {tasks['is_active']}       
                            """)
                else:
                    print("Task don't found! ")          
            case 4:
                id = int(input("Enter id of task: "))
                title = input("Enter title for update or skip: ")
                caption = input("Enter caption or update or skip: ")
                status = input("Enter status (true/false) or skip: ")
                st = await update(id, title, caption, status)
                if st:
                    print("Update succsefull!")
            case 5: 
                id = int(input("Enter id of task to delete: "))
                st = await delete(id)
                if st:
                    print("Delete succsefull!")
            case 0:
                print("Exit")
                break
            case _:
                print("Error in chouse operation")

if __name__ == "__main__":
    asyncio.run(main())
