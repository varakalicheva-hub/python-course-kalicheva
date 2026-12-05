"""
Задача 3 (advanced). Обработка логов с уровнями.

Лог — список строк "LEVEL:message".

3.1. Верните dict: {уровень: количество записей}.
3.2. Верните список сообщений уровня "ERROR".
3.3. Верните список уровней, отсортированных по
     убыванию частоты (key=lambda).
3.4. Верните True, если есть и "ERROR", и "WARN".
3.5. Верните список сообщений длиной > 4 в верхнем регистре.
"""


def level_counts(logs):
    my_dict = {}

    for i in logs:
        my_list = i.split(":")
        keys = my_dict.keys()
        if my_list[0] in keys:
            my_dict[my_list[0]] += 1
        else:
            my_dict[my_list[0]] = 1 
    
    return my_dict

def error_messages(logs):
    return [i.split(":")[1] for i in logs if i.split(":")[0] == "ERROR"]


def levels_by_frequency(logs):
    my_dict = level_counts(logs)
    return sorted(my_dict, key=lambda i: my_dict[i], reverse=True)


def has_error_and_warn(logs):    
    my_dict = level_counts(logs)
    return "ERROR" in my_dict and "WARN" in my_dict


def long_messages_upper(logs):
    return [i.split(":")[1].upper() for i in logs if len(i.split(":")[1]) > 4]


if __name__ == "__main__":
    logs = ["INFO:start", "WARN:slow", "ERROR:fail", "INFO:done", "ERROR:crash"]
    assert level_counts(logs) == {"INFO": 2, "WARN": 1, "ERROR": 2}
    assert error_messages(logs) == ["fail", "crash"]
    assert levels_by_frequency(logs) == ["INFO", "ERROR", "WARN"]
    assert has_error_and_warn(logs) is True
    assert long_messages_upper(logs) == ["START", "CRASH"]
    print("task3 (advanced): все тесты пройдены.")
