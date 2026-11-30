class Student:
    def __init__(self, name, branch, semester):
        self.name = name
        self.branch = branch
        self.semester = semester

    def display_info(self):
        return (
            f"Name: {self.name}\n"
            f"Branch: {self.branch}\n"
            f"Semester: {self.semester}"
        )