# Project 2: Student Performance Tracker
# Concepts: dictionaries, sets, loops, conditionals, and comparisons

students = {
    "Alex": 85,
    "John": 45,
    "Sarah": 92,
    "Mike": 38,
    "Emma": 76,
    "David": 92
}

# Create empty sets to store students
passed = set()
failed = set()
excellent = set()

# Track the highest score
highest_score = 0

# Analyse each student
for name, score in students.items():

    if score >= 50:
        passed.add(name)

    if score >= 90:
        excellent.add(name)

    if score < 50:
        failed.add(name)

    if score > highest_score:
        highest_score = score

# Display the results
print("Passed students:", passed)
print("Failed students:", failed)
print("Total passed:", len(passed))
print("Total failed:", len(failed))
print("Excellent students:", excellent)
print("Highest score:", highest_score)
