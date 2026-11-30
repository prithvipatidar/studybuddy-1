import tkinter as tk

from student import Student
from gui import StudyBuddyApp


def main():
    print("================================")
    print("          STUDYBUDDY")
    print("================================")

    name = input("Enter your name: ")
    branch = input("Enter your branch: ")
    semester = input("Enter your semester: ")

    student = Student(
        name,
        branch,
        semester
    )

    root = tk.Tk()

    app = StudyBuddyApp(
        root,
        student
    )

    root.mainloop()


if __name__ == "__main__":
    main()