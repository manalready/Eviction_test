"""
TASK: Create a StudentGradeManager class.

Requirements:
1. Store students and their grades (student → list of grades).
2. Add student with empty grade list.
3. Add grade for specific student (0-100 range).
4. Calculate average grade for a student.
5. Get student with highest average.
6. Add validation for grades (0-100 range).

Example Usage:
    manager = StudentGradeManager()
    manager.add_student("Alice")
    manager.add_grade("Alice", 85)
    manager.add_grade("Alice", 92)
    print(manager.get_average("Alice"))  # 88.5
"""

# Custom Errors - IMPLEMENT THESE
class StudentExistsAlreadyError(Exception):
    pass

class StudentDoesNotExistsError(Exception):
    pass

class NameMustBeStringError(Exception):
    pass

class InvalidScoreError(Exception):
    pass

class ScoreOutOfRangeError(Exception):
    pass


class StudentGradeManager:
    def __init__(self):
        self.students = {}  # { name: [grades] }

    def add_student(self, name: str) -> bool:
        if not isinstance(name, str):
            raise NameMustBeStringError("Student name must be a string.")
        name = name.strip()
        if not name:
            raise NameMustBeStringError("Student name cannot be empty.")
        if name in self.students:
            raise StudentExistsAlreadyError(f"Student '{name}' already exists.")

        self.students[name] = []
        return True

    def add_grade(self, name: str, score: float) -> bool:
        if name not in self.students:
            raise StudentDoesNotExistsError(f"Student '{name}' does not exist.")

        if not isinstance(score, (int, float)):
            raise InvalidScoreError("Score must be a number.")
        if not (0 <= score <= 100):
            raise ScoreOutOfRangeError("Score must be between 0 and 100.")

        self.students[name].append(float(score))
        return True

    def get_average(self, name: str) -> float:
        if name not in self.students:
            raise StudentDoesNotExistsError(f"Student '{name}' does not exist.")

        grades = self.students[name]
        if not grades:
            return 0.0
        return sum(grades) / len(grades)

    def get_student_with_highest_average(self) -> str:
        if not self.students:
            return None

        best_student = None
        best_average = -1.0

        for student, grades in self.students.items():
            if grades:  # only consider students with grades
                avg = sum(grades) / len(grades)
                if avg > best_average:
                    best_average = avg
                    best_student = student

        return best_student

    def get_all_grades(self, name: str) -> list:
        if name not in self.students:
            raise StudentDoesNotExistsError(f"Student '{name}' does not exist.")
        return self.students[name]

    def get_all_students(self) -> list:
        return list(self.students.keys())

if __name__ == '__main__':
    manager = StudentGradeManager()
    manager.add_student("Alice")
    manager.add_grade("Alice", 85)
    manager.add_grade("Alice", 92)
    print(manager.get_average("Alice"))