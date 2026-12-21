"""Самостійна робота № 16: графи — обхід ушир (BFS), пошук углиб (DFS) та алгоритм Дейкстри."""

import heapq
import random
from collections import deque


def bfs(graph, start):
    """Обхід графа ушир. graph[v] — список сусідів вершини v. Повертає порядок відвідування. O(V + E)."""
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        vertex = queue.popleft()           # беремо вершину з початку черги
        order.append(vertex)
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)      # позначаємо при додаванні в чергу, щоб не додати двічі
                queue.append(neighbor)
    return order


def dfs(graph, start):
    """Пошук углиб (рекурсивно). Повертає порядок відвідування. O(V + E)."""
    visited = set()
    order = []

    def visit(vertex):
        visited.add(vertex)
        order.append(vertex)
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visit(neighbor)            # йдемо вглиб, доки є непройдені сусіди

    visit(start)
    return order


def dijkstra(graph, start, target):
    """Найкоротший шлях між start і target у зваженому графі.

    graph[v] — список пар (сусід, вага); ваги мають бути невід'ємними.
    Повертає (відстань, шлях). Якщо шляху немає — (inf, []). Час: O((V + E) log V).
    """
    for edges in graph:
        for _, weight in edges:
            if weight < 0:
                raise ValueError("Алгоритм Дейкстри не працює з від'ємними вагами ребер")

    dist = [float("inf")] * len(graph)
    prev = [None] * len(graph)
    dist[start] = 0
    heap = [(0, start)]                    # купа пар (відстань, вершина)

    while heap:
        d, vertex = heapq.heappop(heap)
        if d > dist[vertex]:               # застарілий запис — вже знайдено коротший шлях
            continue
        if vertex == target:               # найкоротший шлях до цілі остаточно знайдено
            break
        for neighbor, weight in graph[vertex]:
            new_dist = d + weight
            if new_dist < dist[neighbor]:  # релаксація ребра
                dist[neighbor] = new_dist
                prev[neighbor] = vertex
                heapq.heappush(heap, (new_dist, neighbor))

    if dist[target] == float("inf"):
        return float("inf"), []

    path = []
    vertex = target
    while vertex is not None:              # відновлюємо шлях від цілі до старту
        path.append(vertex)
        vertex = prev[vertex]
    return dist[target], path[::-1]


# ---------- допоміжні функції для перевірки ----------

def floyd_warshall(graph):
    """Незалежна перевірка: відстані між усіма парами вершин. O(V^3)."""
    n = len(graph)
    d = [[float("inf")] * n for _ in range(n)]
    for v in range(n):
        d[v][v] = 0
        for u, w in graph[v]:
            d[v][u] = min(d[v][u], w)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
    return d


def path_length(graph, path):
    """Сума ваг ребер уздовж шляху (мінімальна вага серед паралельних ребер)."""
    total = 0
    for a, b in zip(path, path[1:]):
        total += min(w for u, w in graph[a] if u == b)
    return total


def main():
    # ---- Приклад із завдання: BFS та DFS ----
    graph = [
        [1, 2],
        [3, 4],
        [5],
        [],
        [5],
        [],
    ]
    start = 0

    print("Для обходу графу ушир:")
    for vertex in bfs(graph, start):
        print(f"BFS відвідано: {vertex}")

    print("\nДля пошуку углиб:")
    for vertex in dfs(graph, start):
        print(f"DFS відвідано: {vertex}")

    assert bfs(graph, start) == [0, 1, 2, 3, 4, 5]
    assert dfs(graph, start) == [0, 1, 3, 4, 5, 2]

    # Граф з недосяжними вершинами та цикл
    assert bfs([[1], [], [0]], 0) == [0, 1]                 # вершина 2 недосяжна з 0
    assert dfs([[1], [0, 2], [1]], 0) == [0, 1, 2]          # цикл між 0 і 1 не зациклює обхід
    assert bfs([[]], 0) == [0] and dfs([[]], 0) == [0]      # одна вершина

    # ---- Алгоритм Дейкстри: мережа доставки з 6 вузлів (ребра двосторонні) ----
    edges = [(0, 1, 7), (0, 2, 9), (0, 5, 14), (1, 2, 10), (1, 3, 15),
             (2, 3, 11), (2, 5, 2), (3, 4, 6), (4, 5, 9)]
    weighted = [[] for _ in range(6)]
    for a, b, w in edges:
        weighted[a].append((b, w))
        weighted[b].append((a, w))

    distance, path = dijkstra(weighted, 0, 4)
    print(f"\nНайкоротший шлях 0 -> 4: {' -> '.join(map(str, path))}, довжина = {distance}")
    assert (distance, path) == (20, [0, 2, 5, 4])

    # Граничні випадки
    assert dijkstra(weighted, 3, 3) == (0, [3])                         # старт збігається з ціллю
    assert dijkstra([[(1, 1)], [], []], 0, 2) == (float("inf"), [])     # шляху немає
    try:
        dijkstra([[(1, -1)], []], 0, 1)
    except ValueError as error:
        print(f"ValueError: {error}")

    # Порівняння з алгоритмом Флойда — Воршалла на випадкових орієнтованих графах
    for _ in range(1000):
        n = random.randint(1, 7)
        g = [[] for _ in range(n)]
        for _ in range(random.randint(0, 15)):
            g[random.randrange(n)].append((random.randrange(n), random.randint(1, 10)))
        reference = floyd_warshall(g)
        for s in range(n):
            for t in range(n):
                dist, p = dijkstra(g, s, t)
                assert dist == reference[s][t]
                if p:
                    assert p[0] == s and p[-1] == t and path_length(g, p) == dist
    print("Перевірка Дейкстри на 1000 випадкових графах: OK")

    # BFS та DFS відвідують рівно ті вершини, що досяжні зі старту, і кожну по одному разу
    for _ in range(1000):
        n = random.randint(1, 8)
        g = [[random.randrange(n) for _ in range(random.randint(0, 3))] for _ in range(n)]
        reach = {s for s, row in enumerate(floyd_warshall([[(u, 1) for u in r] for r in g])[0])
                 if row != float("inf")}
        for order in (bfs(g, 0), dfs(g, 0)):
            assert len(order) == len(set(order)) and set(order) == reach
    print("Перевірка BFS та DFS на 1000 випадкових графах: OK")


if __name__ == "__main__":
    main()
