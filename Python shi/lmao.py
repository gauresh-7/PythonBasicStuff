students = {
    "b": {"math": 93, "gaming": 400, "pizzahistory": 900},
    "A": {"Math": 100, "Chem": 90, "phy": 92}
}

t = 0
s = 0
all_marks = []

for subject_dict in students.values():
    t += sum(subject_dict.values())
    s += len(subject_dict)
    all_marks.extend(subject_dict.values())


for x in all_marks:
    if x < 100:
        print(x)

print("All marks:", all_marks)
print("Highest mark:", max([max(marks.values()) for marks in students.values()]))
print("Lowest mark:", min([min(marks.values()) for marks in students.values()]))
print("Total marks:", t)
print("Number of subjects:", s)
print("Average marks:", t / s)