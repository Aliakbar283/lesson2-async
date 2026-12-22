from dotenv import load_dotenv
import asyncpg
import os

load_dotenv()

async def connection():
    try:
        con = await asyncpg.connect(
            user = "postgres",
            database = "taskmanager2_db",
            host = "localhost",
            password = os.getenv("password_db"),
            port = 5432
        )
        return con
    except Exception as error:
        print(f"Error in connection: {error}")

async def create_table():
    try:
        con = await connection()
        await con.execute("""
                          CREATE TABLE IF NOT EXISTS Task(
                              id serial primary key,
                              title varchar(100),
                              caption text,
                              created_at timestamp default now(),
                              is_active boolean default false
                          )
                          """)
        return True
    except Exception as error:
        print(f"Error in create table: {error}")
    finally:
        await con.close()

async def create_task(title: str, caption: str):
    try:
        con = await connection()
        await con.execute(
            """INSERT INTO Task(title, caption) VALUES($1, $2)""",
            title, caption
        )
        return True
    except Exception as error:
        print(f"Error in create task: {error}")
        return False
    finally:
        await con.close()
        
async def show():
    try:
        con = await connection()
        task = await con.fetch("""
                               select * from Task
                               """)
        return task 
    except Exception as error:
        print(f"Error in show: {error}")
    finally:
        await con.close()
            
async def search_task(id):
    try:
        con = await connection()
        task = await con.fetchrow(
                """SELECT * FROM task WHERE id = $1;""",
                id,
            )
        return task
    except Exception as error:
        print(f"Error in get task by id: {error}")
        return None
    finally:
        await con.close()

async def update(id: int, title: str, caption: str, status: str):
    try:
        con = await connection()
        task = await search_task(id)  
        if not task:
            print("Task not found")
            return False

        if title == "":
            title = task['title']
        if caption == "":
            caption = task['caption']
        if status == "":
            is_active = task['is_active']
        else:
            is_active = status.lower() in ("true", "1", "yes", "да")
            
        await con.execute("""
                          update task
                          set title = $1, caption = $2, is_active = $3 
                          where id = $4""", title, caption, is_active, id)
        return True
    except Exception as error:
        print(f"Error in update: {error}")
        return False
    finally:
        await con.close()

async def delete(id):
    try:
        con = await connection()
        await con.execute("""DELETE FROM Task WHERE id = $1;""", id)  # В asyncpg используется $1 вместо %s
        return True
    except Exception as error:
        print(f"Error in delete: {error}")
        return False
    finally:
        await con.close()
