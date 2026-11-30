from task import Task


class StudyManager:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title, subject, priority, deadline):
        task = Task(
            self.next_id,
            title,
            subject,
            priority,
            deadline
        )

        self.tasks.append(task)
        self.next_id += 1

    def get_tasks(self):
        return self.tasks

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                task.mark_complete()
                return True

        return False

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                self.tasks.remove(task)
                return True

        return False

    def search_tasks(self, keyword):
        results = []

        keyword = keyword.lower()

        for task in self.tasks:
            if (
                keyword in task.title.lower()
                or keyword in task.subject.lower()
            ):
                results.append(task)

        return results

    def get_progress(self):
        total = len(self.tasks)

        if total == 0:
            return 0

        completed = 0

        for task in self.tasks:
            if task.completed:
                completed += 1

        return int((completed / total) * 100)