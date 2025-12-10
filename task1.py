import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter


def create_odesa_transport_network():
    G = nx.Graph()
    
    # Додаємо вершини (райони/ключові точки Одеси)
    nodes = [
        ("Залізничний вокзал", {"type": "transport_hub"}),
        ("Привоз", {"type": "market"}),
        ("Дерибасівська", {"type": "center"}),
        ("Аркадія", {"type": "resort"}),
        ("Таїрова", {"type": "residential"}),
        ("Черемушки", {"type": "residential"}),
        ("Поселок Котовського", {"type": "residential"}),
        ("Пересипь", {"type": "industrial"}),
        ("Молдаванка", {"type": "residential"}),
        ("Фонтан", {"type": "resort"}),
        ("Центральний автовокзал", {"type": "transport_hub"}),
        ("Порт", {"type": "industrial"}),
        ("Лузанівка", {"type": "resort"}),
        ("Слобідка", {"type": "residential"}),
        ("7-й кілометр", {"type": "market"}),
    ]
    
    G.add_nodes_from(nodes)
    
    # Додаємо ребра з вагами (час у хвилинах)
    edges = [
        # Центральні з'єднання
        ("Залізничний вокзал", "Привоз", {"weight": 5, "transport": "трамвай"}),
        ("Залізничний вокзал", "Дерибасівська", {"weight": 10, "transport": "тролейбус"}),
        ("Привоз", "Дерибасівська", {"weight": 7, "transport": "трамвай"}),
        ("Привоз", "Молдаванка", {"weight": 8, "transport": "маршрутка"}),
        ("Дерибасівська", "Порт", {"weight": 10, "transport": "тролейбус"}),
        ("Дерибасівська", "Аркадія", {"weight": 15, "transport": "трамвай"}),
        
        # Курортні райони
        ("Аркадія", "Фонтан", {"weight": 10, "transport": "маршрутка"}),
        ("Фонтан", "Черемушки", {"weight": 12, "transport": "тролейбус"}),
        ("Аркадія", "Таїрова", {"weight": 15, "transport": "маршрутка"}),
        
        # Спальні райони
        ("Таїрова", "Черемушки", {"weight": 10, "transport": "тролейбус"}),
        ("Таїрова", "7-й кілометр", {"weight": 12, "transport": "маршрутка"}),
        ("Черемушки", "Центральний автовокзал", {"weight": 8, "transport": "тролейбус"}),
        ("Центральний автовокзал", "Залізничний вокзал", {"weight": 7, "transport": "тролейбус"}),
        
        # Пересип та околиці
        ("Пересипь", "Залізничний вокзал", {"weight": 12, "transport": "трамвай"}),
        ("Пересипь", "Лузанівка", {"weight": 8, "transport": "маршрутка"}),
        ("Пересипь", "Поселок Котовського", {"weight": 15, "transport": "трамвай"}),
        ("Лузанівка", "Поселок Котовського", {"weight": 10, "transport": "маршрутка"}),
        
        # Слобідка
        ("Слобідка", "Пересипь", {"weight": 6, "transport": "маршрутка"}),
        ("Слобідка", "Поселок Котовського", {"weight": 20, "transport": "маршрутка"}),
        
        # Молдаванка
        ("Молдаванка", "Залізничний вокзал", {"weight": 10, "transport": "трамвай"}),
        ("Молдаванка", "Центральний автовокзал", {"weight": 8, "transport": "маршрутка"}),
        
        # 7-й кілометр
        ("7-й кілометр", "Центральний автовокзал", {"weight": 15, "transport": "маршрутка"}),
        
        # Додаткові з'єднання
        ("Привоз", "Пересипь", {"weight": 10, "transport": "трамвай"}),
        ("Порт", "Пересипь", {"weight": 15, "transport": "маршрутка"}),
    ]
    
    G.add_edges_from([(u, v, d) for u, v, d in edges])
    
    return G


def analyze_graph(G):
    print("=" * 70)
    print("АНАЛІЗ ТРАНСПОРТНОЇ МЕРЕЖІ ОДЕСИ")
    print("=" * 70)
    
    # Базові характеристики
    print("\n БАЗОВІ ХАРАКТЕРИСТИКИ:")
    print("-" * 40)
    print(f"  Кількість вершин (районів): {G.number_of_nodes()}")
    print(f"  Кількість ребер (маршрутів): {G.number_of_edges()}")
    print(f"  Щільність графа: {nx.density(G):.4f}")
    print(f"  Граф зв'язний: {'Так' if nx.is_connected(G) else 'Ні'}")
    
    # Ступені вершин
    print("\n СТУПЕНІ ВЕРШИН:")
    print("-" * 40)
    degrees = dict(G.degree())
    sorted_degrees = sorted(degrees.items(), key=lambda x: x[1], reverse=True)
    
    for node, degree in sorted_degrees:
        print(f"  {node}: {degree}")
    
    degree_values = list(degrees.values())
    print(f"\n  Середній ступінь: {sum(degree_values)/len(degree_values):.2f}")
    print(f"  Мінімальний ступінь: {min(degree_values)}")
    print(f"  Максимальний ступінь: {max(degree_values)}")
    
    # Центральності
    print("\n ЦЕНТРАЛЬНІСТЬ ВЕРШИН:")
    print("-" * 40)
    
    betweenness = nx.betweenness_centrality(G)
    sorted_betweenness = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:5]
    print("  Топ-5 за посередництвом (betweenness):")
    for node, value in sorted_betweenness:
        print(f"    {node}: {value:.4f}")
    
    closeness = nx.closeness_centrality(G)
    sorted_closeness = sorted(closeness.items(), key=lambda x: x[1], reverse=True)[:5]
    print("\n  Топ-5 за близькістю (closeness):")
    for node, value in sorted_closeness:
        print(f"    {node}: {value:.4f}")
    
    # Метричні характеристики
    if nx.is_connected(G):
        print("\n МЕТРИЧНІ ХАРАКТЕРИСТИКИ:")
        print("-" * 40)
        print(f"  Діаметр графа: {nx.diameter(G)}")
        print(f"  Радіус графа: {nx.radius(G)}")
        print(f"  Центр графа: {', '.join(nx.center(G))}")
        print(f"  Середня довжина шляху: {nx.average_shortest_path_length(G):.2f}")
    
    return degrees


def visualize_graph(G, degrees):
    """
    Візуалізує граф транспортної мережі.
    """
    plt.figure(figsize=(14, 10))
    plt.title('Транспортна мережа Одеси', fontsize=16, fontweight='bold')
    
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    # Кольори для типів районів
    type_colors = {
        'transport_hub': '#FF6B6B',
        'market': '#4ECDC4',
        'center': '#FFE66D',
        'resort': '#95E1D3',
        'residential': '#A8D5E2',
        'industrial': '#F38181',
    }
    
    node_colors = [type_colors.get(G.nodes[n]['type'], 'gray') for n in G.nodes()]
    node_sizes = [300 + 150 * degrees[n] for n in G.nodes()]
    
    # Кольори для типів транспорту
    transport_colors = {
        'трамвай': '#E74C3C',
        'тролейбус': '#3498DB',
        'маршрутка': '#2ECC71',
    }
    edge_colors = [transport_colors.get(G.edges[e]['transport'], 'gray') for e in G.edges()]
    
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=node_sizes, alpha=0.9)
    nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=2, alpha=0.7)
    nx.draw_networkx_labels(G, pos, font_size=8, font_weight='bold')
    
    # Ваги ребер
    edge_labels = {(u, v): f"{d['weight']} хв" for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=6)
    
    # Легенда
    legend_elements = [
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=color, 
                   markersize=10, label=type_name)
        for type_name, color in type_colors.items()
    ]
    plt.legend(handles=legend_elements, loc='upper left', title='Тип району')
    
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('task1_graph.png', dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()
    
    print("\n Візуалізацію збережено: task1_graph.png")


if __name__ == "__main__":
    Graph = create_odesa_transport_network()
    degrees = analyze_graph(Graph)
    visualize_graph(Graph, degrees)