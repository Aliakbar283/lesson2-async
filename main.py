from connection import *
import asyncio

async def task_menu(user_id: int):
    while True:
        n = int(input("\n===Task Menu===\n1) Create task\n2) View Tasks\n3) Find task by id\n4) Update task\n5) Delete task\n0) Logout\nChoose one: "))
        match n:
            case 1:
                print("Create task!")
                title = input("Enter title your task: ")
                caption = input("Enter caption your task: ")
                status = await create_task(user_id, title, caption)
                if status:
                    print("Create task successful!")
                else:
                    print("Error in create")

            case 2:
                print("Your tasks!")
                tasks = await show(user_id)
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
                id = int(input("Enter id of task: "))
                task = await search_task(id, user_id)
                if task:
                    print(f"""
    Task id: {task['id']}
    Task title: {task['title']}
    Task caption: {task['caption']}    
    Task created at: {task['created_at']}
    Task status: {task['is_active']}       
                    """)
                else:
                    print("Task not found!")

            case 4:
                id = int(input("Enter id of task: "))
                title = input("Enter title for update or skip: ")
                caption = input("Enter caption for update or skip: ")
                status = input("Enter status (true/false) or skip: ")
                st = await update(id, user_id, title, caption, status)
                if st:
                    print("Update successful!")

            case 5:
                id = int(input("Enter id of task to delete: "))
                st = await delete(id, user_id)
                if st:
                    print("Delete successful!")

            case 0:
                print("Logged out")
                break

            case _:
                print("Error in choose operation")

async def main():
    await create_tables()
    while True:
        n = int(input("\n===Auth Menu===\n1) Register\n2) Login\n0) Exit\nChoose one: "))
        match n:
            case 1:
                username = input("Enter username: ")
                password = input("Enter password: ")
                if await register_user(username, password):
                    print("Registration successful! Now you can login.")
                else:
                    print("Registration failed.")

            case 2:
                username = input("Enter username: ")
                password = input("Enter password: ")
                user_id = await login_user(username, password)
                if user_id:
                    print(f"Welcome, {username}!")
                    await task_menu(user_id)
                else:
                    print("Invalid username or password!")

            case 0:
                print("Exit")
                break

            case _:
                print("Error in choose operation")

if __name__ == "__main__":
    asyncio.run(main())


