from collections import deque
from task1 import create_odesa_transport_network


def dfs_path(graph, start, goal, path=None):
    if path is None:
        path = []
    
    path = path + [start]
    
    if start == goal:
        return path
    
    for neighbor in graph.neighbors(start):
        if neighbor not in path:
            new_path = dfs_path(graph, neighbor, goal, path)
            if new_path:
                return new_path
    
    return None


def dfs_iterative(graph, start, goal):
    stack = [(start, [start])]
    visited = set()
    
    while stack:
        vertex, path = stack.pop()
        
        if vertex == goal:
            return path
        
        if vertex not in visited:
            visited.add(vertex)
            
            # Додаємо сусідів у стек (у зворотному порядку для консистентності)
            for neighbor in sorted(graph.neighbors(vertex), reverse=True):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    
    return None


def bfs_path(graph, start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    
    while queue:
        vertex, path = queue.popleft()
        
        if vertex == goal:
            return path
        
        for neighbor in graph.neighbors(vertex):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    
    return None


def dfs_all_nodes(graph, start):
    visited = []
    stack = [start]
    
    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            visited.append(vertex)
            # Додаємо сусідів у зворотному порядку
            for neighbor in sorted(graph.neighbors(vertex), reverse=True):
                if neighbor not in visited:
                    stack.append(neighbor)
    
    return visited


def bfs_all_nodes(graph, start):
    visited = []
    queue = deque([start])
    visited_set = {start}
    
    while queue:
        vertex = queue.popleft()
        visited.append(vertex)
        
        for neighbor in sorted(graph.neighbors(vertex)):
            if neighbor not in visited_set:
                visited_set.add(neighbor)
                queue.append(neighbor)
    
    return visited


def compare_algorithms(G, start, goal):
    print(f"\n Пошук шляху: {start} → {goal}")
    print("-" * 60)
    
    # DFS
    dfs_result = dfs_path(G, start, goal)
    print(f"\n  DFS шлях: {' → '.join(dfs_result)}")
    print(f"  Довжина (кількість ребер): {len(dfs_result) - 1}")
    
    # BFS
    bfs_result = bfs_path(G, start, goal)
    print(f"\n  BFS шлях: {' → '.join(bfs_result)}")
    print(f"  Довжина (кількість ребер): {len(bfs_result) - 1}")
    
    # Аналіз
    print("\n  Порівняння:")
    if len(dfs_result) == len(bfs_result):
        print("  Обидва алгоритми знайшли шлях однакової довжини.")
    elif len(dfs_result) > len(bfs_result):
        print(f"  BFS знайшов коротший шлях (на {len(dfs_result) - len(bfs_result)} ребер менше).")
    else:
        print(f"  DFS знайшов коротший шлях (на {len(bfs_result) - len(dfs_result)} ребер менше).")
    
    return dfs_result, bfs_result


def main():
    G = create_odesa_transport_network()
    
    print("=" * 70)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ DFS ТА BFS")
    print("=" * 70)
    
    # Тест 1: Короткий шлях
    print("\n" + "=" * 70)
    print("ТЕСТ 1: Близькі вершини")
    compare_algorithms(G, "Залізничний вокзал", "Дерибасівська")
    
    # Тест 2: Середній шлях
    print("\n" + "=" * 70)
    print("ТЕСТ 2: Середня відстань")
    compare_algorithms(G, "Аркадія", "Пересипь")
    
    # Тест 3: Довгий шлях
    print("\n" + "=" * 70)
    print("ТЕСТ 3: Далекі вершини")
    compare_algorithms(G, "Поселок Котовського", "7-й кілометр")
    
    # Тест 4: Периферійні вершини
    print("\n" + "=" * 70)
    print("ТЕСТ 4: Периферійні вершини")
    compare_algorithms(G, "Слобідка", "Фонтан")
    
    # Обхід всього графа
    print("\n" + "=" * 70)
    print("ОБХІД ВСЬОГО ГРАФА")
    print("=" * 70)
    
    start_node = "Залізничний вокзал"
    
    dfs_order = dfs_all_nodes(G, start_node)
    print(f"\n  DFS порядок обходу від '{start_node}':")
    print(f"  {' → '.join(dfs_order)}")
    
    bfs_order = bfs_all_nodes(G, start_node)
    print(f"\n  BFS порядок обходу від '{start_node}':")
    print(f"  {' → '.join(bfs_order)}")
    
    # Висновки
    print("\n" + "=" * 70)
    print("ВИСНОВКИ")
    print("=" * 70)
    print("""
    DFS (Depth-First Search) - пошук у глибину:
     • Використовує стек (LIFO)
     • Йде "вглиб" графа, досліджуючи кожну гілку до кінця
     • НЕ гарантує найкоротший шлях
     • Ефективний для пошуку будь-якого шляху
     • Менше використання пам'яті для глибоких графів

    BFS (Breadth-First Search) - пошук у ширину:
     • Використовує чергу (FIFO)
     • Досліджує всіх сусідів поточного рівня перед переходом далі
     • ГАРАНТУЄ найкоротший шлях (за кількістю ребер)
     • Оптимальний для невагових графів
     • Більше використання пам'яті для широких графів

    У транспортній мережі:
     • BFS краще підходить для пошуку маршруту з мінімумом пересадок
     • DFS може знайти довші маршрути через особливості обходу
     • Для оптимізації за часом потрібен алгоритм Дейкстри (Завдання 3)
    """)


if __name__ == "__main__":
    main()