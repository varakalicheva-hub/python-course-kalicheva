"""
Задача 5 (advanced). Таблица оценок: аналитика по студентам.

Таблица — список списков: строки — студенты, столбцы — оценки.
Имена студентов — отдельный список names той же длины.

5.1. Верните плоский список всех оценок.
5.2. Верните список средних оценок по студентам.
5.3. Верните список имён студентов со средним >= 4.5.
5.4. Верните dict: {имя: средняя оценка}.
5.5. Верните список имён студентов, отсортированных
     по средней оценке по убыванию.
"""
# names = ["Ann", "Bob", "Cara"]
# grades = [[5, 5, 4], [3, 3, 4], [5, 5, 5]]

def flat(grades):
    result = []
    for student_grades in grades:
        for grade in student_grades:
            result.append(grade)
    return result

def averages(grades):
    result = []
    for student_grades in grades:
        average_grade = sum(student_grades)/len(student_grades)
        result.append(average_grade)
    return result

def top_students(names, grades):
    my_list = []
    avgs = averages(grades)
    for i, avg in enumerate(avgs):
        if avg >= 4.5:
            my_list.append(names[i])
    return my_list

def name_to_average(names, grades):
    d = {}
    avgs = averages(grades)
    for i, avg in enumerate(avgs):
        d[names[i]] = avg
    return d 

# 5.5. Верните список имён студентов, отсортированных по средней оценке по убыванию.
def sorted_names(names, grades):
    unsorted = name_to_average(names, grades)
    return sorted(unsorted, key = unsorted.get, reverse=True)


if __name__ == "__main__":
    names = ["Ann", "Bob", "Cara"]
    grades = [[5, 5, 4], [3, 3, 4], [5, 5, 5]]
    assert flat(grades) == [5, 5, 4, 3, 3, 4, 5, 5, 5]
    assert averages(grades) == [14 / 3, 10 / 3, 5.0]
    assert top_students(names, grades) == ["Cara"]
    assert name_to_average(names, grades) == {
        "Ann": 14 / 3,
        "Bob": 10 / 3,
        "Cara": 5.0,
    }
    assert sorted_names(names, grades) == ["Cara", "Ann", "Bob"]
    print("task5 (advanced): все тесты пройдены.")
