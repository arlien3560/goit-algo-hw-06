import heapq
from task1 import create_odesa_transport_network


def deijkstra(graph, start):
    # Ініціалізація
    distances = {node: float('infinity') for node in graph.nodes()}
    distances[start] = 0
    
    # Словник для зберігання шляхів
    paths = {node: [] for node in graph.nodes()}
    paths[start] = [start]
    
    # Пріоритетна черга: (відстань, вершина)
    priority_queue = [(0, start)]
    
    # Множина відвіданих вершин
    visited = set()
    
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        
        # Пропускаємо, якщо вже відвідали
        if current_node in visited:
            continue
        
        visited.add(current_node)
        
        # Перевіряємо всіх сусідів
        for neighbor in graph.neighbors(current_node):
            weight = graph[current_node][neighbor]['weight']
            distance = current_distance + weight
            
            # Якщо знайшли коротший шлях
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                paths[neighbor] = paths[current_node] + [neighbor]
                heapq.heappush(priority_queue, (distance, neighbor))
    
    return distances, paths


def find_all_shortest_paths(G):
    all_paths = {}
    all_distances = {}
    
    for node in G.nodes():
        distances, paths = deijkstra(G, node)
        all_distances[node] = distances
        all_paths[node] = paths
    
    return all_distances, all_paths


def print_shortest_path(G, start, end, all_distances, all_paths):
    distance = all_distances[start][end]
    path = all_paths[start][end]
    
    print(f"\n  {start} → {end}")
    print(f"  Шлях: {' → '.join(path)}")
    print(f"  Загальний час: {distance} хв")
    
    # Деталізація по ребрах
    if len(path) > 1:
        print("  Деталі маршруту:")
        for i in range(len(path) - 1):
            u, v = path[i], path[i + 1]
            edge_data = G[u][v]
            print(f"    • {u} → {v}: {edge_data['weight']} хв ({edge_data['transport']})")


def main():
    G = create_odesa_transport_network()
    
    print("=" * 70)
    print("АЛГОРИТМ ДЕЙКСТРИ: НАЙКОРОТШІ ШЛЯХИ")
    print("=" * 70)
    
    # Інформація про ваги
    print("\n ВАГИ РЕБЕР (час у хвилинах):")
    print("-" * 50)
    for u, v, data in sorted(G.edges(data=True), key=lambda x: x[2]['weight']):
        print(f"  {u} ↔ {v}: {data['weight']} хв ({data['transport']})")
    
    # Знаходимо всі найкоротші шляхи
    print("\n⏳ Обчислення найкоротших шляхів...")
    all_distances, all_paths = find_all_shortest_paths(G)
    
    # Демонстрація конкретних маршрутів
    print("\n" + "=" * 70)
    print("ПРИКЛАДИ НАЙКОРОТШИХ МАРШРУТІВ")
    print("=" * 70)
    
    test_pairs = [
        ("Залізничний вокзал", "Аркадія"),
        ("Поселок Котовського", "7-й кілометр"),
        ("Слобідка", "Таїрова"),
        ("Привоз", "Фонтан"),
        ("Пересипь", "Дерибасівська"),
    ]
    
    for start, end in test_pairs:
        print_shortest_path(G, start, end, all_distances, all_paths)
    
    # Матриця відстаней
    print("\n" + "=" * 70)
    print("МАТРИЦЯ НАЙКОРОТШИХ ВІДСТАНЕЙ (хвилини)")
    print("=" * 70)
    
    nodes = list(G.nodes())
    
    # Скорочені назви для таблиці
    short_names = {
        "Залізничний вокзал": "Вокзал",
        "Привоз": "Привоз",
        "Дерибасівська": "Дериб.",
        "Аркадія": "Аркад.",
        "Таїрова": "Таїр.",
        "Черемушки": "Черем.",
        "Поселок Котовського": "Котовс.",
        "Пересипь": "Перес.",
        "Молдаванка": "Молд.",
        "Фонтан": "Фонтан",
        "Центральний автовокзал": "Автов.",
        "Порт": "Порт",
        "Лузанівка": "Лузан.",
        "Слобідка": "Слоб.",
        "7-й кілометр": "7-км",
    }
    
    # Заголовок таблиці
    header = "        |" + "|".join(f"{short_names[n]:^7}" for n in nodes)
    print(header)
    print("-" * len(header))
    
    for node1 in nodes:
        row = f"{short_names[node1]:>7} |"
        for node2 in nodes:
            if node1 == node2:
                row += f"{'--':^7}|"
            else:
                dist = all_distances[node1][node2]
                row += f"{dist:^7}|"
        print(row)
    
    # Статистика
    print("\n" + "=" * 70)
    print("СТАТИСТИКА МЕРЕЖІ")
    print("=" * 70)
    
    all_dists = []
    for n1 in nodes:
        for n2 in nodes:
            if n1 != n2:
                all_dists.append(all_distances[n1][n2])
    
    print(f"\n  Мінімальний час між вершинами: {min(all_dists)} хв")
    print(f"  Максимальний час між вершинами: {max(all_dists)} хв")
    print(f"  Середній час подорожі: {sum(all_dists)/len(all_dists):.1f} хв")
    
    # Найдовші маршрути
    print("\n  Найдовші маршрути:")
    longest = []
    for n1 in nodes:
        for n2 in nodes:
            if n1 != n2:
                longest.append((n1, n2, all_distances[n1][n2]))
    
    longest.sort(key=lambda x: x[2], reverse=True)
    for start, end, dist in longest[:5]:
        print(f"    {start} → {end}: {dist} хв")
    
    # Найкоротші маршрути (не нульові)
    print("\n  Найкоротші маршрути:")
    shortest = sorted(longest, key=lambda x: x[2])
    for start, end, dist in shortest[:5]:
        print(f"    {start} → {end}: {dist} хв")
    
    # Порівняння з BFS
    print("\n" + "=" * 70)
    print("ПОРІВНЯННЯ ДЕЙКСТРИ З BFS")
    print("=" * 70)
    
    from task2 import bfs_path
    
    print("\n  Приклад: Поселок Котовського → 7-й кілометр")
    
    # BFS
    bfs_result = bfs_path(G, "Поселок Котовського", "7-й кілометр")
    bfs_time = sum(G[bfs_result[i]][bfs_result[i+1]]['weight'] 
                   for i in range(len(bfs_result)-1))
    
    # Dijkstra
    dijkstra_path = all_paths["Поселок Котовського"]["7-й кілометр"]
    dijkstra_time = all_distances["Поселок Котовського"]["7-й кілометр"]
    
    print(f"\n  BFS шлях: {' → '.join(bfs_result)}")
    print(f"  BFS час: {bfs_time} хв (ребер: {len(bfs_result)-1})")
    
    print(f"\n  Дейкстра шлях: {' → '.join(dijkstra_path)}")
    print(f"  Дейкстра час: {dijkstra_time} хв (ребер: {len(dijkstra_path)-1})")
    
    if dijkstra_time < bfs_time:
        print(f"\n  Дейкстра знайшов швидший маршрут на {bfs_time - dijkstra_time} хв!")
    elif dijkstra_time == bfs_time:
        print("\n  Обидва алгоритми знайшли однаково швидкий маршрут.")
    
    print("""
     ВИСНОВОК:
     • BFS знаходить шлях з мінімальною кількістю РЕБЕР (пересадок)
     • Дейкстра знаходить шлях з мінімальною ВАГОЮ (часом)
     • У транспортній мережі Дейкстра дає реально оптимальний маршрут
    """)


if __name__ == "__main__":
    raise SystemExit(main())