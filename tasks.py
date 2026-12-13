class Task:
    count = 0

    def __init__(self, title, priority = "medium", done = False):
        self.title = title
        self.priority = priority
        self.done = done
        Task.count += 1

    def mark_done(self):
        """Marks task as completed."""
        self.done = True

    def describe(self):
        """Returns a formatted string using the object's attributes"""
        return f"Task: {self.title}| Priority: {self.priority}| Completed: {self.done}|"


class RecurringTask(Task):
    def __init__(self, title, priority="medium", done=False, frequency="d"): #⬅️[1] 
        super().__init__(title, priority, done)
        self.frequency = frequency

    def describe(self):
        """Calls super().describe() first and extends 
        it to include a frequency attribute."""
        description_from_task = super().describe()

        if self.frequency == "d":
            frequency_display = "daily"
        elif self.frequency == "w":
            frequency_display = "weekly"
        else:
            frequency_display = "unknown"

        return f"{description_from_task} Frequency: {frequency_display}"