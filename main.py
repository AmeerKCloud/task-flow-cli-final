from tasks import Task, RecurringTask
from task_utils import PrintMenu, PRIORITY_WEIGHTS, clean_title, create_task, filter_tasks, sort_priority, get_stats, format_task_line, print_task, shuffle_tasks, validate_input, validate_priority, file_handling, random_motivational_quote
import os

print_menus = PrintMenu()

MAX_TASKS = 20  

stored_data_tasks = []

all_tasks = []

total_completed = 0 

def print_all_tasks_summary(all_tasks):
    """Recieves the 'all_tasks' list; calculates & prints the # & % 
    of tasks completed from the current list of task objects as well as the odd or even."""

    completed_count, percent_done, streak_score, is_even = get_stats(all_tasks=all_tasks) 

    print(f"\n# of tasks completed: {completed_count}")
    print(f"Percentage completed: {percent_done}")
    print(f"Your streak score: {streak_score}")
    print(f"Is amount completed even? {is_even}")

def print_single_task_summary(task):
    print(f"\nTitle:    {task.title}   ({type(task.title).__name__})") 
    print(f"Done:     {task.done}    ({type(task.done).__name__})")
    print(f"Weight:   {PRIORITY_WEIGHTS[task.priority]}        ({type(PRIORITY_WEIGHTS[task.priority]).__name__})")

def total_marked_done():
    """
    Increments 'total_completed' every time a task is marked done.
    Accumulates & tracks total # of tasks completed over the life 
    of this program.
    """
    global total_completed
    total_completed += 1
    return total_completed


if os.path.exists("data.txt"):
    
    """The code within this 'if-else' statement is all to do with reading
    & reloading already saved/stored data from a 'data.txt' file."""

    with open(file="data.txt") as f:
        for line in f:

            clean_string = line.strip()

            if clean_string == "":
                continue

            string_list = clean_string.split("|")
            
            if len(string_list) != 5:
                continue

            if string_list[0] == "one":
                if string_list[3] == "True":
                    one_time_task = Task(title=string_list[1], priority=string_list[2], done=True)
                else:
                    one_time_task = Task(title=string_list[1], priority=string_list[2])
                stored_data_tasks.append(one_time_task)
            else:
                if string_list[3] == "True":
                    habitual_task = RecurringTask(title=string_list[1], priority=string_list[2], done=True, frequency=string_list[4])
                else:
                    habitual_task = RecurringTask(title=string_list[1], priority=string_list[2], frequency=string_list[4])
                stored_data_tasks.append(habitual_task)

        for task in stored_data_tasks:
            if task.done == True:
                total_marked_done()

        already_completed = total_completed
        print(f"Total # of tasks already completed: {already_completed}")

        all_tasks = stored_data_tasks.copy()
        stored_length = len(stored_data_tasks)
else:
    stored_length = 0
    already_completed = 0


while True:

    print_menus.menu_1()

    menu_1_user_choice = validate_input(input("Choose one numerical option:\n"), print_menus.menu_1_choices_numbered)

    if menu_1_user_choice == False:
        continue
    elif menu_1_user_choice == 1:

        if len(all_tasks) < MAX_TASKS:

            title_input = clean_title(input("Enter task title:\n"))
            if not title_input or '|' in title_input:
                print("Cannot leave task title field blank or use '|' in title. Try again.")
                continue
            priority_input = input("Enter one of the following (low/medium/high priority):\n").strip().lower()

            if priority_input != "":
                if not validate_priority(priority_input):
                    print("Priority must be low, medium, or high")
                    continue

            while True:
                print_menus.menu_1a()
                task_type = validate_input(input("Choose one numerical option:\n"), print_menus.menu_1a_choices_numbered)

                if not task_type:
                    continue
                elif task_type == 1:
                    one_time_task = create_task(title = title_input, priority = priority_input)
                    all_tasks.append(one_time_task)
                    break
                elif task_type == 2:
                    while True:
                        frequency = input("Enter 'D' for Daily, or 'W' for Weekly:\n").lower().strip()
                        if frequency not in ["d", "w"]:
                            print("Please only enter one of the choices provided.")
                        else:
                            break
                    habitual_task = create_task(title = title_input, priority = priority_input, frequency = frequency)
                    all_tasks.append(habitual_task)
                    break

        else:
            print(f"You have reached your limit of {MAX_TASKS} pending tasks. Complete some tasks before adding more.")

    elif menu_1_user_choice == 2:
        if all_tasks:
            while True:
                print_menus.menu_2()
                view_tasks_type = validate_input(input("Choose one numerical option:\n"), print_menus.menu_2_choices_numbered)

                if view_tasks_type == False:
                    continue
                elif view_tasks_type == 1:

                    for index in range(len(all_tasks)):
                        print_task(task=all_tasks[index], task_index=index)

                elif view_tasks_type == 2:
                    done_tasks = filter_tasks(tasks=all_tasks, done=True)
                    for index in range(len(done_tasks)):
                        print_task(task=done_tasks[index], task_index=index)
                elif view_tasks_type == 3:
                    incomplete_tasks = filter_tasks(tasks=all_tasks)
                    for index, task in enumerate(incomplete_tasks):
                        print(format_task_line(task=task, task_index=index))
                elif view_tasks_type == 4:
                    while True:
                        print_menus.menu_2a()
                        priority_order = validate_input(input("Choose one numerical option:\n"), print_menus.menu_2a_choices_numbered)

                        if not priority_order:
                            continue

                        if priority_order == 1:
                            sorted_by_priority = sort_priority(all_tasks=all_tasks, reverse=True)
                            for index in range(len(sorted_by_priority)):
                                print_task(task=sorted_by_priority[index], task_index=index)
                        elif priority_order == 2:
                            sorted_by_priority = sort_priority(all_tasks=all_tasks)
                            for index in range(len(sorted_by_priority)):
                                print_task(task=sorted_by_priority[index], task_index=index)
                        else:
                            break
                elif view_tasks_type == 5:
                    shuffle_tasks(tasks=all_tasks)
                    print("Your tasks have been shuffled.")
                else:
                    break
        else:
            print("You currently have no tasks to show.")

    elif menu_1_user_choice == 3:
        if all_tasks:
            title_input = input("Enter task title:\n").lower().strip()
            priority_input = input("Enter one of the following (low/medium/high priority):\n").lower().strip()
            if priority_input == "":
                priority_input = "medium"
            frequency_input = input("Enter 'D' for Daily, 'W' for Weekly, or 'O' for one-time:\n").lower().strip() #⬅️ 'O' not provided choice, doesnt match, loop moves onto 1-time task.
            count_down = len(all_tasks)

            
            for task in all_tasks:
                if hasattr(task, "frequency"):
                    if task.title == title_input and task.priority == priority_input and task.frequency == frequency_input:
                        if task.done == False:
                            task.mark_done()
                            total_marked_done()
                            print(f"Hurray! 🥳 You just completed the following task Title: {task.title}, Priority: {task.priority}, Frequency: {task.frequency}! 🎉\n")
                            random_motivational_quote()
                            break
                        else:
                            print(f"You've already completed a task with these attributes.")
                            break
                    else:
                        count_down -= 1
                else:
                    """This 'else' should target task objects without a 'frequency'' attribute if user chooses to leave the frequency field empty."""
                    if task.title == title_input and task.priority == priority_input and frequency_input not in ["d", "w"]:
                        if task.done == False:
                            task.mark_done()
                            total_marked_done()
                            print(f"Hurray! 🥳 You just completed the following task Title:{task.title}, Priority: {task.priority}, Frequency: one time task! 🎉\n")
                            random_motivational_quote()
                            break
                        else:
                            print(f"You've already completed this task.")
                            break
                    else:
                        count_down -= 1
                if count_down == 0:
                    print("Sorry. No task matching those attributes exists.")
        else:
            print("You currently have no tasks.")
    elif menu_1_user_choice == 4:
        if all_tasks:
            while True:
                print_menus.menu_3()
                view_stat_type = validate_input(input("Choose one numerical option:\n"), print_menus.menu_3_choices_numbered)

                if view_stat_type == False:
                    continue
                elif view_stat_type == 1:
                    print_all_tasks_summary(all_tasks=all_tasks)
                elif view_stat_type == 2:
                    title_input = input("Enter task title:\n").lower().strip()
                    priority_input = input("Enter one of the following (low/medium/high priority):\n").lower()
                    if priority_input == "":
                        priority_input = "medium"
                    frequency_input = input("Enter 'D' for Daily, 'W' for Weekly, or 'O' for one-time:\n").lower().strip()

                    if frequency_input not in ["d", "w"]:
                        frequency_input = ""

                    found = False

                    for task in all_tasks:
                        task_frequency = getattr(task, "frequency", "")

                        if task.title == title_input and task.priority == priority_input and task_frequency == frequency_input:
                            found = True

                            print_single_task_summary(task=task)

                            break

                    if not found:
                        print("Sorry. No task matching those attributes exists.")

                elif view_stat_type == 3:
                    incomplete_tasks = filter_tasks(tasks=all_tasks)
                    for index, task in enumerate(incomplete_tasks[:3]):
                        print(format_task_line(task=task, task_index=index))
                elif view_stat_type == 4:
                    completed_tasks = filter_tasks(tasks=all_tasks, done=True)
                    for index, task in enumerate(completed_tasks[-5:]):
                        print(format_task_line(task=task, task_index=index))
                else:
                    break
        else:
            print("You currently have no tasks.")

    elif menu_1_user_choice == 5:

        if os.path.exists(path="data.txt"):
            with open(file="data.txt", mode="w") as f:
                pass

        """The code within this 'elif' bloc past this comment is sifting for duplicate task objects via comparing their attributes. 
        After removing the duplicates from the 'all_tasks' list, all of the task objects are written to the 'data.txt' file."""

        if not all_tasks:
            """If the program is running for the 1st time, & data.txt file doesn't exist, & user didn't creat any task objects; this 'if' sttmnt is triggered."""
            print("You currently have no tasks.")
            break

        elif len(all_tasks) > stored_length:
            unique_tasks = []
            seen = []

            for task in all_tasks:
                key = (isinstance(task, RecurringTask), task.title, task.priority, getattr(task, "frequency", None))

                if key in seen:
                    print(f"Task '{task.title}' is a duplicate. Not added to data file.")
                else:
                    seen.append(key)
                    unique_tasks.append(task)

            all_tasks[:] = unique_tasks

            file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
            break

        elif total_completed > already_completed:
            """This 'elif' bloc only executes if the # of total tasks completed increased from previous tally of already_completed tasks.
            No new tasks need to have been created. Only their completion attribute changes."""
            file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
            newly_completed = total_completed - already_completed
            print(f"You completed {newly_completed} tasks this session.\n")
            random_motivational_quote()
            break

        else:
            """If length of 'all_tasks' list has not increased from length of 'stored_length' list, 
            then only rewrite back what already was stored"""
            file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
            print("No new changes made.")
            break
    else:
        print(f"{menu_1_user_choice} is not a option. Try again.")

# ...