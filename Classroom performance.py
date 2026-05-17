def average_marks(students):
    averages = {}
    
    for name, marks in students.items():
        avg = sum(marks) / len(marks)
        averages[name] = round(avg, 2)
    
    return averages

def top_scorer(averages):
    top_student = max(averages, key=averages.get)
    return top_student
