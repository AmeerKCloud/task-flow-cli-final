# module: helper functions, constants

from tasks import Task, RecurringTask
import random

VALID_PRIORITIES = ("low", "medium", "high")

PRIORITY_WEIGHTS = {
    "low" : 1,
    "medium" : 2,
    "high" : 3,
    }

def validate_priority(priority):
    """takes the priority text the user typed and checks it against VALID_PRIORITIES, 
    returns True if the text is in there and False if not."""

    if priority in VALID_PRIORITIES:
        return True
    else:
        return False


def clean_title(title):
    """Cleans the users title input; make it lower case & devoid of all spaces &/ or next line."""
    cleaned_title = title.lower().strip()
    return cleaned_title

def create_task(**kwargs):
    """Builds a Task or RecurringTask from keyword arguments based on if 
    'frequency' argument is detected.

    A non-empty 'frequency' means RecurringTask; otherwise a plain Task.
    Any key left out (e.g. priority) falls back to the constructor's default.
    """

    priority = kwargs.pop("priority", "")
    frequency = kwargs.pop("frequency", "")

    if frequency:
        if priority:
            return RecurringTask(frequency=frequency, priority= priority, **kwargs)
        
        return RecurringTask(frequency=frequency, **kwargs)

    if priority:
        return Task(priority=priority, **kwargs)
    
    return Task(**kwargs)

def filter_tasks(tasks, done=False):
    """Returns a list of task objects matching a status, ie done = True or False."""
    matching_tasks = []
    for task in tasks:
        if task.done == done:
            matching_tasks.append(task)
    return matching_tasks

def format_task_line(task, task_index):
    """takes a task & it's index# & produces one clean, ready-to-print line of text describing it."""

    if task.done == False:
        return f"[ ] {task_index + 1}. {task.describe()}"
    else:
        return f"[X] {task_index + 1}. {task.describe()}"

def print_task(task, task_index):
    print(format_task_line(task=task, task_index=task_index))

def sort_tasks(tasks, key_func, reverse=False):
    """Accepts a function (e.g. lambda t: PRIORITY_WEIGHTS[t.priority]) to sort by."""
    return sorted(tasks, key=key_func, reverse=reverse)

def verify_priority_int(priority):
    """Returns the integer weight for a priority and raises an error if the weight isn't an int."""

    weight = PRIORITY_WEIGHTS[priority]

    if isinstance(weight, int):
        return weight
    raise TypeError(f"The weight for '{priority}' should be an int, but it is a {type(weight).__name__}.")  #⬅️ The error message names the actual type. type(weight).__name__gives text such as str, so a bad weight reads "the weight for 'high' should be an int, but it is a str."

def sort_priority(**kwargs):
    """Returns a list in either highest-to-lowest priority (or the opposite) 
    order of task objects based on their priority attribute."""
    all_tasks = kwargs.pop("all_tasks")
    reverse = kwargs.pop("reverse", False)

    sorted_by_priority = sort_tasks(
        tasks= all_tasks,
        key_func=lambda task: verify_priority_int(task.priority),
        reverse=reverse                                                
    )
    return sorted_by_priority

def get_stats(all_tasks):
    """Return the stats as a tuple (completed_count, percent_done, streak_score, is_even)."""
    total_tasks = len(all_tasks)
    completed_count = 0

    for task in all_tasks:
        if task.done == True:
            completed_count += 1

    streak_score = 2 ** completed_count

    if completed_count % 2 == 0:
        is_even = True
    else:
        is_even = False

    percent_done = round((completed_count / total_tasks) * 100, 2)
    return (completed_count, percent_done, streak_score, is_even)

def validate_input(input_prompt, num_choices_list):
    """Catches any non-numerical or blank user entries."""

    try:
        user_input = int(input_prompt)
    except ValueError:
        print("Invalid entry. Cannot leave field blank or enter non-numerical entry.")
        return False

    if user_input not in num_choices_list:
        print("Only enter one of the numerical choices provided in the menu")
        return False
    return user_input


def random_motivational_quote():
    """Prints random motivational quotes upon completion of a task & exiting program after completing tasks."""
    rand_quotes = ["You got this!!", "One step at a time!", "Do better!", "Don't quit now!", "You're almost there!", "Quitting is for losers"]
    rand_quote = random.choice(rand_quotes)
    print(rand_quote)

def shuffle_tasks(tasks):
    """Shuffles list of task"""
    random.shuffle(tasks)

def file_handling(file_name, task_list, task_class, mode="r",):
    """Handles the file by either reading from or writing to it."""
    with open(file=file_name, mode=mode) as f:
        for stored_task in task_list:
            if isinstance(stored_task, task_class):
                marker = "recurring"
                frequency = stored_task.frequency
            else:
                marker = "one"
                frequency = ""
            string_list = [marker, stored_task.title, stored_task.priority, str(stored_task.done), frequency]
            data_string = "|".join(string_list)
            f.write(data_string + "\n")

class PrintMenu:
    def __init__(self):
        self.menu_1_choices_numbered = [1,2,3,4,5]
        self.menu_1a_choices_numbered = [1,2]
        self.menu_2_choices_numbered = [1,2,3,4,5,6]
        self.menu_2a_choices_numbered = [1,2,3]
        self.menu_3_choices_numbered = [1,2,3,4,5]

    def menu_1(self):
        """The main menu."""
        print("""
        === TaskFlow ===
        1. Add task
        2. List tasks
        3. Mark task done
        4. Show stats
        5. Exit
        """)

    def menu_1a(self):
        """One time or recurring task?."""
        print("Task type — (1) One-time or (2) Recurring")

    def menu_2(self):
        """2nd menu: Lists tasks."""
        print("""
        === 🌸 ===
        1. View all tasks
        2. View completed tasks only
        3. View incomplete tasks only
        4. Sort by priority
        5. Shuffle my tasks
        6. Return to main menu
        """)

    def menu_2a(self):
        """View by priority"""

        print("""
        === 📏 ===
        1. Highest to lowest
        2. Lowest to highest
        3. Return to main menu
        """)

    def menu_3(self):
        """3rd menu: shows stats."""
        print("""
        === ⭐ ===
        1. View summary of all tasks
        2. View details of specific task
        3. View your next 3 tasks
        4. View your last 5 completed tasks
        5. Return to main menu
        """)