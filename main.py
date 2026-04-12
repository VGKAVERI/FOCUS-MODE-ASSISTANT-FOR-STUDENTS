import time

FILE_NAME = "tasks.txt"

# ---------------- VALIDATION FUNCTIONS ----------------
def validate_time(value):
    if value.isdigit():
        num = int(value)
        if num > 0:
            return True
    return False


def validate_menu(choice):
    valid_options = ["1", "2", "3", "4", "5", "6"]
    if choice in valid_options:
        return True
    return False


# ---------------- TIMER FUNCTION ----------------
def start_timer(minutes):
    total_seconds = minutes * 60
    print(f"\nTimer started for {minutes} minutes")

    while total_seconds > 0:
        mins = total_seconds // 60
        secs = total_seconds % 60

        print(f"Time Left: {mins:02d}:{secs:02d}", end="\r")

        time.sleep(1)
        total_seconds -= 1

    print("\nTime's up! Take a break.")


# ---------------- FILE HANDLING FUNCTIONS ----------------
def add_task(task):
    try:
        with open(FILE_NAME, "a") as file:
            file.write(task + "\n")
        print("Task added successfully!")
    except Exception as e:
        print("Error adding task:", e)


def view_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()

            if len(tasks) == 0:
                print("No tasks available.")
            else:
                print("\nYour Tasks:")
                for i in range(len(tasks)):
                    print(str(i+1) + ". " + tasks[i].strip())

    except FileNotFoundError:
        print("Task file not found.")


def delete_task():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()

        if len(tasks) == 0:
            print("No tasks to delete.")
            return

        for i in range(len(tasks)):
            print(str(i+1) + ". " + tasks[i].strip())

        num = input("Enter task number to delete: ")

        if num.isdigit():
            num = int(num)
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)

                with open(FILE_NAME, "w") as file:
                    file.writelines(tasks)

                print("Deleted task:", removed.strip())
            else:
                print("Invalid number!")
        else:
            print("Enter a valid number!")

    except Exception as e:
        print("Error deleting task:", e)


def search_task(keyword):
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()

        found = False

        for task in tasks:
            if keyword.lower() in task.lower():
                print("Found:", task.strip())
                found = True

        if not found:
            print("No matching task found.")

    except Exception as e:
        print("Error searching task:", e)


# ---------------- MENU ----------------
def show_menu():
    print("\n====== Focus Mode Assistant ======")
    print("1. Start Timer")
    print("2. Add Task")
    print("3. View Tasks")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Exit")


# ---------------- MAIN FUNCTION ----------------
def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if not validate_menu(choice):
            print("Invalid choice! Try again.")
            continue

        if choice == "1":
            time_input = input("Enter minutes: ")
            if validate_time(time_input):
                start_timer(int(time_input))
            else:
                print("Invalid time!")

        elif choice == "2":
            task = input("Enter task: ").strip()
            if task != "":
                add_task(task)
            else:
                print("Empty task not allowed!")

        elif choice == "3":
            view_tasks()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            keyword = input("Enter keyword to search: ")
            search_task(keyword)

        elif choice == "6":
            print("Exiting program...")
            break


# ---------------- ENTRY POINT ----------------
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Unexpected error:", e)