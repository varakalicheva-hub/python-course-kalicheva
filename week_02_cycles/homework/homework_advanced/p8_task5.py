# p8_task5.py — Домашняя работа 8, продвинутый уровень.
# Задача 5. Скользящее окно по логу сессий с кортежами.
#
# Сессии — список кортежей (user, start, end), start/end — int.
# Гарантируется, что start <= end, но интервалы могут пересекаться.
#
# Подзадачи:
#   10.1. Вернуть кортеж (min_start, max_end) — общий диапазон времени.
#   10.2. Вернуть список кортежей (user, start, end) в порядке start,
#         при равенстве — по user (сортировка стабильна).
#   10.3. Вернуть максимальное число одновременно активных сессий
#         (через события +1/-1 и while по отсортированным событиям).
#   10.4. Вернуть множество пользователей, у которых был хотя бы
#         один интервал, полностью содержащийся в другом
#         (через двойной while).
#   10.5. Вернуть словарь {user: суммарное время, покрытое
#         объединением его сессий} (учёт пересечений, через while).


def time_span(sessions: list[tuple[str, int, int]]) -> tuple[int | None, int | None]:
    """Общий диапазон времени."""
    if not sessions:
        return (None, None)
    min_start = min(s[1] for s in sessions)
    max_end = max(s[2] for s in sessions)
    return (min_start, max_end)


def sorted_sessions(sessions: list[tuple[str, int, int]]) -> list[tuple[str, int, int]]:
    """Сортировка по (start, user)."""
    temp = [(start, user, end) for user, start, end in sessions]
    temp.sort()
    return [(user, start, end) for start, user, end in temp]


def max_concurrent(sessions: list[tuple[str, int, int]]) -> int:
    """Максимальное число одновременно активных сессий."""
    events = []
    for user, start, end in sessions:
        events.append((start, 1))
        events.append((end, -1))

    events.sort()

    active = 0
    max_active = 0
    i = 0
    while i < len(events):
        active += events[i][1]
        if active > max_active:
            max_active = active
        i += 1

    return max_active

def contained_users(sessions: list[tuple[str, int, int]]) -> set[str]:
    """Пользователи с интервалом, вложенным в другой интервал."""
    result = set()
    n = len(sessions)
    i = 0

    while i < n:
        user1, start1, end1 = sessions[i]
        j = 0
        while j < n:
            if i != j:
                user2, start2, end2 = sessions[j]
                if start2 <= start1 and end1 <= end2 and (start1, end1) != (start2, end2):
                    result.add(user1)
            j += 1
        i += 1

    return result


def merged_duration_by_user(sessions: list[tuple[str, int, int]]) -> dict[str, int]:
    """{user: длина объединения его интервалов}."""
    by_user = {}
    for user, start, end in sessions:
        if user not in by_user:
            by_user[user] = []
        by_user[user].append((start, end))

    result = {}
    for user in by_user:
        intervals = by_user[user]
        intervals.sort()

        total = 0
        cur_start, cur_end = intervals[0]
        i = 1

        while i < len(intervals):
            next_start, next_end = intervals[i]
            if next_start <= cur_end:
                if next_end > cur_end:
                    cur_end = next_end
            else:
                total += cur_end - cur_start
                cur_start = next_start
                cur_end = next_end
            i += 1

        total += cur_end - cur_start
        result[user] = total

    return result

# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    S = [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("alice", 20, 30),
        ("carol", 8, 9),
    ]

    assert time_span(S) == (0, 30)
    assert time_span([]) == (None, None)

    assert sorted_sessions(S) == [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("carol", 8, 9),
        ("alice", 20, 30),
    ]
    assert sorted_sessions([]) == []

    assert max_concurrent(S) == 3
    assert max_concurrent([]) == 0

    assert contained_users(S) == {"carol"}
    assert contained_users([("a", 0, 5), ("b", 0, 5)]) == set()

    assert merged_duration_by_user(S) == {"alice": 20, "bob": 10, "carol": 1}
    assert merged_duration_by_user([("a", 0, 10), ("a", 5, 15)]) == {"a": 15}
    assert merged_duration_by_user([]) == {}

    print("p8_task10 (advanced): все assert-тесты пройдены.")
