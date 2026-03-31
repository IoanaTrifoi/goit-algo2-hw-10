from colorama import Fore, Style, init

# Initialize colorama for colored output
init()

class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        # Basic teacher information
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()

def create_schedule(subjects, teachers):
    remaining_subjects = set(subjects)
    schedule = []

    while len(remaining_subjects) > 0:
        best_teacher = None
        best_coverage = set()

        for teacher in teachers:
   
            current_coverage = teacher.can_teach_subjects.intersection(remaining_subjects)
           
            if len(current_coverage) == 0:
                continue

            if best_teacher is None:
                best_teacher = teacher
                best_coverage = current_coverage
            else:
                if len(current_coverage) > len(best_coverage):
                    best_teacher = teacher
                    best_coverage = current_coverage
                elif len(current_coverage) == len(best_coverage):
                    if teacher.age < best_teacher.age:
                        best_teacher = teacher
                        best_coverage = current_coverage

        if best_teacher is None:
            print(Fore.RED + "It is impossible to cover all subjects with the available teachers." + Style.RESET_ALL)
            return None

        best_teacher.assigned_subjects = best_coverage
        schedule.append(best_teacher)
        remaining_subjects = remaining_subjects.difference(best_coverage)

    return schedule

if __name__ == "__main__":
   
    subjects = {"Mathematics", "Physics", "Chemistry", "Computer Science", "Biology"}

    
    teachers = [
        Teacher("John", "Smith", 45, "john.smith@example.com", {"Mathematics", "Physics"}),
        Teacher("Emily", "Brown", 38, "emily.brown@example.com", {"Chemistry"}),
        Teacher("Michael", "Wilson", 50, "michael.wilson@example.com", {"Computer Science", "Mathematics"}),
        Teacher("Sarah", "Johnson", 29, "sarah.johnson@example.com", {"Biology", "Chemistry"}),
        Teacher("David", "Miller", 35, "david.miller@example.com", {"Physics", "Computer Science"}),
        Teacher("Laura", "Davis", 42, "laura.davis@example.com", {"Biology"}),
    ]

    schedule = create_schedule(subjects, teachers)

    # Output the result
    if schedule:
        print(Fore.CYAN + "Class Schedule:" + Style.RESET_ALL)
        for teacher in schedule:
            print(
                Fore.GREEN + f"{teacher.first_name} {teacher.last_name}, {teacher.age} years old, email: {teacher.email}" + Style.RESET_ALL
            )
            print(
                Fore.YELLOW + f"   Teaches: {', '.join(teacher.assigned_subjects)}\n" + Style.RESET_ALL
            )