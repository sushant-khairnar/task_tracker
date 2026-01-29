# Command-Line Task Tracker

tasks = []  # List to store tasks

# Infinite loop to keep program running
while True:
    print("\n--- Task Tracker ---")
    print("add      - Add a task")
    print("view     - View tasks")
    print("complete - Complete a task")
    print("exit     - Exit program")

    # Take user command
    command = input("Enter command: ").lower()

    # Add a new task
    if command == "add":
        task = input("Enter task: ").strip()
        if task:
            tasks.append(task)  # Add task to list
            print("Task added successfully.")
        else:
            print("Task cannot be empty.")

    # View all tasks
    elif command == "view":
        if not tasks:
            print("No tasks available.")
        else:
            # Display tasks with numbering
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    # Mark a task as completed
    elif command == "complete":
        if not tasks:
            print("No tasks to complete.")
            continue

        # Show task list
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

        index = input("Enter task number to complete: ")

        # Validate numeric input
        if not index.isdigit():
            print("Please enter a valid number.")
            continue

        index = int(index)

        # Check valid task number
        if index < 1 or index > len(tasks):
            print("Invalid task number.")
        else:
            # Mark task as completed
            tasks[index - 1] = "[x] " + tasks[index - 1]
            print("Task marked as completed.")

    # Exit the program
    elif command == "exit":
        print("Error!")
        break

    # Handle invalid command
    else:
        print("Invalid command.")
