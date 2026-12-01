FILENAME = "subject_data.txt"


def main():
    """Program to load and display subject data from file."""
    subjects = load_subjects(FILENAME)
    display_subject_details(subjects)


def load_subjects(filename=FILENAME):
    """Read data from file formatted like: subject,lecturer,number of students.

    Return a nested list, e.g. [['CP1401', 'Ada Lovelace', 192], ...]
    """
    subjects = []
    with open(filename) as input_file:
        for line in input_file:
            parts = line.strip().split(',')
            parts[2] = int(parts[2])
            subjects.append(parts)
    return subjects


def display_subject_details(subjects):
    """Display subject details in aligned columns."""
    for code, lecturer, students in subjects:
        print(f"{code} is taught by {lecturer:<12} and has {students:>3} students")


main()