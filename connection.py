from dotenv import load_dotenv
import asyncpg
import os

load_dotenv()

async def connection():
    try:
        con = await asyncpg.connect(
            user="postgres",
            database="taskmanager2_db",
            host="localhost",
            password=os.getenv("password_db"),
            port=5432
        )
        return con
    except Exception as error:
        print(f"Error in connection: {error}")

async def create_tables():
    con = await connection()
    try:
        await con.execute("""
            CREATE TABLE IF NOT EXISTS Users(
                id serial primary key,
                username varchar(50) unique not null,
                password text not null
            )
        """)
        await con.execute("""
            CREATE TABLE IF NOT EXISTS Task(
                id serial primary key,
                user_id int references Users(id) on delete cascade,
                title varchar(100),
                caption text,
                created_at timestamp default now(),
                is_active boolean default false
            )
        """)
    finally:
        if con:
            await con.close()

async def register_user(username: str, password: str):
    con = await connection()
    try:
        await con.execute(
            "INSERT INTO Users(username, password) VALUES($1, $2)",
            username, password
        )
        return True
    except Exception as error:
        print(f"Error in register (maybe username exists): {error}")
        return False
    finally:
        if con:
            await con.close()

async def login_user(username: str, password: str):
    con = await connection()
    try:
        user = await con.fetchrow(
            "SELECT id FROM Users WHERE username = $1 AND password = $2",
            username, password
        )
        return user['id'] if user else None
    finally:
        if con:
            await con.close()

async def create_task(user_id: int, title: str, caption: str):
    con = await connection()
    try:
        await con.execute(
            """INSERT INTO Task(user_id, title, caption) VALUES($1, $2, $3)""",
            user_id, title, caption
        )
        return True
    except Exception as error:
        print(f"Error in create task: {error}")
        return False
    finally:
        if con:
            await con.close()

async def show(user_id: int):
    con = await connection()
    try:
        tasks = await con.fetch(
            """SELECT * FROM Task WHERE user_id = $1 ORDER BY id""",
            user_id
        )
        return tasks
    except Exception as error:
        print(f"Error in show: {error}")
    finally:
        if con:
            await con.close()

async def search_task(id: int, user_id: int):
    con = await connection()
    try:
        task = await con.fetchrow(
            """SELECT * FROM Task WHERE id = $1 AND user_id = $2;""",
            id, user_id
        )
        return task
    except Exception as error:
        print(f"Error in get task by id: {error}")
        return None
    finally:
        if con:
            await con.close()

async def update(id: int, user_id: int, title: str, caption: str, status: str):
    con = await connection()
    try:
        task = await search_task(id, user_id)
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

        await con.execute(
            """
            UPDATE Task
            SET title = $1, caption = $2, is_active = $3 
            WHERE id = $4 AND user_id = $5
            """,
            title, caption, is_active, id, user_id
        )
        return True
    except Exception as error:
        print(f"Error in update: {error}")
        return False
    finally:
        if con:
            await con.close()

async def delete(id: int, user_id: int):
    con = await connection()
    try:
        await con.execute(
            """DELETE FROM Task WHERE id = $1 AND user_id = $2;""",
            id, user_id
        )
        return True
    except Exception as error:
        print(f"Error in delete: {error}")
        return False
    finally:
        if con:
            await con.close()
