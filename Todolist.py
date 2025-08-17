import mysql.connector 
mydb = mysql.connector.connect(
    host="127.0.0.1",
    port=8888,
    user="root",
    password="Radhakrishna.24",
    database="todolist"
)
cursor = mydb.cursor()
print("connected")

#Add new task
def add_task(task):
    cursor.execute("INSERT INTO tasks (task) VALUES (%s)", (task,))
    mydb.commit()
    print("Task added successfully!")

# View all tasks
def view_tasks():
    cursor.execute("SELECT * FROM tasks")
    for row in cursor.fetchall():
        print(row)

# Mark task as done
def mark_done(task_id):
    cursor.execute("UPDATE tasks SET status='Done' WHERE id=%s", (task_id,))
    mydb.commit()
    print("Task marked as done!")

# Delete task
def delete_task(task_id):
    cursor.execute("DELETE FROM tasks WHERE id=%s", (task_id,))
    mydb.commit()
    print("Task deleted!")
    
while True:
    print("\n--- To-Do List Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        add_task(task)

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        task_id = int(input("Enter task ID: "))
        mark_done(task_id)

    elif choice == "4":
        task_id = int(input("Enter task ID: "))
        delete_task(task_id)

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")