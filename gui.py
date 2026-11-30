import tkinter as tk
from tkinter import ttk, messagebox

from manager import StudyManager
from student import Student


class StudyBuddyApp:
    def __init__(self, root, student):
        self.root = root
        self.student = student

        self.manager = StudyManager()

        self.root.title("StudyBuddy")
        self.root.geometry("950x600")
        self.root.resizable(False, False)

        self.create_interface()

    def create_interface(self):
        title = tk.Label(
            self.root,
            text="StudyBuddy",
            font=("Arial", 26, "bold")
        )
        title.pack(pady=(15, 0))

        subtitle = tk.Label(
            self.root,
            text=f"Welcome, {self.student.name}",
            font=("Arial", 11)
        )
        subtitle.pack(pady=(0, 15))

        info = tk.Label(
            self.root,
            text=(
                f"{self.student.branch}  |  "
                f"Semester {self.student.semester}"
            ),
            font=("Arial", 10)
        )
        info.pack()

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=15)

        tk.Button(
            button_frame,
            text="Add Task",
            width=15,
            command=self.open_add_task
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Complete Task",
            width=15,
            command=self.complete_task
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            button_frame,
            text="Delete Task",
            width=15,
            command=self.delete_task
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            button_frame,
            text="Search",
            width=15,
            command=self.search_task
        ).grid(row=0, column=3, padx=5)

        tk.Button(
            button_frame,
            text="Show All",
            width=15,
            command=self.refresh_tasks
        ).grid(row=0, column=4, padx=5)

        columns = (
            "ID",
            "Task",
            "Subject",
            "Priority",
            "Deadline",
            "Status"
        )

        self.table = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
            height=15
        )

        for column in columns:
            self.table.heading(
                column,
                text=column
            )

        self.table.column("ID", width=50)
        self.table.column("Task", width=250)
        self.table.column("Subject", width=130)
        self.table.column("Priority", width=100)
        self.table.column("Deadline", width=120)
        self.table.column("Status", width=120)

        self.table.pack(
            padx=20,
            pady=10
        )

        self.progress_label = tk.Label(
            self.root,
            text="Progress: 0%",
            font=("Arial", 12, "bold")
        )

        self.progress_label.pack(pady=10)

    def open_add_task(self):
        window = tk.Toplevel(self.root)

        window.title("Add Task")
        window.geometry("400x430")
        window.resizable(False, False)

        tk.Label(
            window,
            text="Add New Task",
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        tk.Label(
            window,
            text="Task Name"
        ).pack()

        title_entry = tk.Entry(
            window,
            width=40
        )
        title_entry.pack(pady=5)

        tk.Label(
            window,
            text="Subject"
        ).pack()

        subject_entry = tk.Entry(
            window,
            width=40
        )
        subject_entry.pack(pady=5)

        tk.Label(
            window,
            text="Priority"
        ).pack()

        priority_box = ttk.Combobox(
            window,
            values=["Low", "Medium", "High"],
            state="readonly"
        )

        priority_box.set("Medium")
        priority_box.pack(pady=5)

        tk.Label(
            window,
            text="Deadline"
        ).pack()

        deadline_entry = tk.Entry(
            window,
            width=40
        )
        deadline_entry.insert(0, "DD-MM-YYYY")
        deadline_entry.pack(pady=5)

        def save_task():
            title = title_entry.get().strip()
            subject = subject_entry.get().strip()
            priority = priority_box.get()
            deadline = deadline_entry.get().strip()

            if not title or not subject or not deadline:
                messagebox.showwarning(
                    "Missing Information",
                    "Please fill all fields.",
                    parent=window
                )
                return

            self.manager.add_task(
                title,
                subject,
                priority,
                deadline
            )

            self.refresh_tasks()

            messagebox.showinfo(
                "Success",
                "Task added successfully.",
                parent=window
            )

            window.destroy()

        tk.Button(
            window,
            text="Save Task",
            width=20,
            command=save_task
        ).pack(pady=20)

    def refresh_tasks(self):
        for item in self.table.get_children():
            self.table.delete(item)

        for task in self.manager.get_tasks():
            self.table.insert(
                "",
                "end",
                values=(
                    task.task_id,
                    task.title,
                    task.subject,
                    task.priority,
                    task.deadline,
                    task.get_status()
                )
            )

        progress = self.manager.get_progress()

        self.progress_label.config(
            text=f"Progress: {progress}%"
        )

    def get_selected_id(self):
        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "Select Task",
                "Please select a task first."
            )
            return None

        values = self.table.item(
            selected[0],
            "values"
        )

        return int(values[0])

    def complete_task(self):
        task_id = self.get_selected_id()

        if task_id is None:
            return

        if self.manager.complete_task(task_id):
            self.refresh_tasks()

            messagebox.showinfo(
                "Done",
                "Task marked as completed."
            )

    def delete_task(self):
        task_id = self.get_selected_id()

        if task_id is None:
            return

        answer = messagebox.askyesno(
            "Delete Task",
            "Are you sure you want to delete this task?"
        )

        if answer:
            self.manager.delete_task(task_id)
            self.refresh_tasks()

    def search_task(self):
        window = tk.Toplevel(self.root)

        window.title("Search Task")
        window.geometry("350x180")

        tk.Label(
            window,
            text="Enter task or subject:"
        ).pack(pady=15)

        search_entry = tk.Entry(
            window,
            width=35
        )
        search_entry.pack()

        def perform_search():
            keyword = search_entry.get().strip()

            if not keyword:
                return

            results = self.manager.search_tasks(keyword)

            for item in self.table.get_children():
                self.table.delete(item)

            for task in results:
                self.table.insert(
                    "",
                    "end",
                    values=(
                        task.task_id,
                        task.title,
                        task.subject,
                        task.priority,
                        task.deadline,
                        task.get_status()
                    )
                )

            window.destroy()

        tk.Button(
            window,
            text="Search",
            command=perform_search
        ).pack(pady=15)