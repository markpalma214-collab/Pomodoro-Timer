import threading
import time
# pomodoro timer project

hit = threading.Event()

def button():
    while True:
        input()
        hit.set()

def countdown(seconds):
    hit.clear()
    total = seconds

    for i in range(seconds, -1, -1):
        if hit.is_set():
            print("\nSkipped!")
            return

        min = i // 60
        sec = i % 60

        elapsed = total - i
        percent = int((elapsed / total) * 100) if total > 0 else 100
        filled = percent // 5          # 20-block bar
        bar = "#" * filled + "-" * (20 - filled)

        print(f"\r {min:02d}:{sec:02d}  [{bar}] {percent:3d}%", end="")
        time.sleep(1)

    print("\n Time's up!")

def task():
    tasks = []
    hours_of_eachtask = []

    threading.Thread(target=button, daemon=True).start()

    while True:
        starter_input = input("Commands: \n1.Add Task \n2.Start Task \n3. Exit ")
        if starter_input == "1":
            print("click exit to go back: ")
            task_name = input("Task name: ")
            hours_task = int(input("how many minutes for this task? "))
            input_hours = hours_task * 60
            tasks.append(task_name)
            hours_of_eachtask.append(input_hours)

        elif starter_input == "2":
            for i, (tasks_name, seconds) in enumerate(zip(tasks, hours_of_eachtask), start=1):
                print(f"\n{i}.{tasks_name} - {seconds} seconds")
                print(f"\nStudy Time: {seconds // 60} minutes")
                print(f"\nPress enter to skip")
                countdown(seconds)
            print("Congratulations you have finished all the tasks!")

        elif starter_input == "3":
            print("Bye")
            break

task()