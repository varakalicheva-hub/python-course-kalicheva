# p8_task4.py — Домашняя работа 4, продвинутый уровень.
# Задача 4. Валидатор пакетов зависимостей.
#
# Пакеты описаны словарём {пакет: множество зависимостей}.
# Зависимости — имена других пакетов.
#
# Подзадачи:
#   9.1. Вернуть множество пакетов, от которых никто не зависит
#        (листья: нет входящих рёбер).
#   9.2. Вернуть множество пакетов, у которых нет зависимостей
#        (корни: пустое множество зависимостей).
#   9.3. Вернуть True, если есть цикл зависимостей
#        (простой DFS с while и множеством visited/stack).
#   9.4. Вернуть список пакетов в порядке топологической сортировки
#        (Kahn: while + словарь входящих степеней + множество готовых).
#        Если есть цикл — вернуть пустой список.
#   9.5. Вернуть словарь {пакет: число транзитивных зависимостей}
#        (все достижимые пакеты, без самого пакета).


def leaf_packages(graph: dict[str, set[str]]) -> set[str]:
    """Пакеты, от которых никто не зависит."""
    all = set()
    for deps in graph.values():
        all.update(deps)
    return {i for i in graph if i not in all}


def root_packages(graph: dict[str, set[str]]) -> set[str]:
    """Пакеты без зависимостей."""
    return {i for i, deps in graph.items() if len(deps) == 0}


def has_cycle(graph: dict[str, set[str]]) -> bool:
    visited = set()

    for start in graph:
        if start in visited:
            continue

        stack = [(start, {start})]

        while stack:
            node, path = stack.pop()
            visited.add(node)

            if node in graph:
                for dep in graph[node]:
                    if dep in path:
                        return True
                    if dep not in visited:
                        stack.append((dep, path | {dep}))

    return False


def topo_order(graph: dict[str, set[str]]) -> list[str]:
    """Топологический порядок или [] при цикле."""
    deps_count = {}
    for name in graph:
        deps_count[name] = len(graph[name])

    ready = {name for name in deps_count if deps_count[name] == 0}
    result = []

    while ready:
        name = ready.pop()
        result.append(name)

        for other in graph:
            if name in graph[other]:
                deps_count[other] -= 1
                if deps_count[other] == 0:
                    ready.add(other)

    if len(result) != len(graph):
        return []
    return result

   
def transitive_counts(graph: dict[str, set[str]]) -> dict[str, int]:
    """{пакет: число всех достижимых зависимостей}."""
    result = {}

    for start in graph:
        seen = set()
        stack = list(graph[start])

        while stack:
            name = stack.pop()
            if name not in seen:
                seen.add(name)
                if name in graph:
                    for dep in graph[name]:
                        if dep not in seen:
                            stack.append(dep)

        seen.discard(start)
        result[start] = len(seen)

    return result
# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    G = {
        "app": {"lib", "utils"},
        "lib": {"utils"},
        "utils": set(),
    }

    assert leaf_packages(G) == {"app"}
    assert leaf_packages({}) == set()

    assert root_packages(G) == {"utils"}
    assert root_packages({}) == set()

    assert has_cycle(G) is False
    assert has_cycle({"a": {"b"}, "b": {"a"}}) is True
    assert has_cycle({"a": {"b"}, "b": {"c"}, "c": set()}) is False
    assert has_cycle({}) is False

    order = topo_order(G)
    assert order.index("utils") < order.index("lib") < order.index("app")
    assert topo_order({"a": {"b"}, "b": {"a"}}) == []
    assert topo_order({}) == []

    assert transitive_counts(G) == {"app": 2, "lib": 1, "utils": 0}
    assert transitive_counts({"a": {"b"}, "b": {"a"}}) == {"a": 1, "b": 1}
    assert transitive_counts({}) == {}

    print("p8_task9 (advanced): все assert-тесты пройдены.")
