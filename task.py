class Task:
    def __init__(self, task_id, title, subject, priority, deadline):
        self.task_id = task_id
        self.title = title
        self.subject = subject
        self.priority = priority
        self.deadline = deadline
        self.completed = False

    def mark_complete(self):
        self.completed = True

    def get_status(self):
        if self.completed:
            return "Completed"
        return "Pending"