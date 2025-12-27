import heapq
from dataclasses import dataclass
from typing import Optional, Dict, List, Tuple

import matplotlib.pyplot as plt
import networkx as nx


def build_portugal_graph() -> nx.Graph:
    """
    Граф "Португалія: 10 міст".
    Вершини — міста.
    Ребра — умовні сполучення між містами.
    Вага — умовна відстань (км).
    """
    g = nx.Graph()

    cities = {
        "Braga": (41.545448, -8.426507),
        "Porto": (41.1496, -8.61099),
        "Aveiro": (40.6144927, -8.6291909),
        "Coimbra": (40.2069837, -8.4292641),
        "Viseu": (40.661, -7.90971),
        "Braganca": (41.80582, -6.75719),
        "Lisbon": (38.736946, -9.142685),
        "Setubal": (38.5244, -8.8882),
        "Evora": (38.5667, -7.9),
        "Faro": (37.019356, -7.93044),
    }

    for name, (lat, lon) in cities.items():
        g.add_node(name, lat=lat, lon=lon)

    edges = [
        ("Braga", "Porto", 55),
        ("Braga", "Viseu", 75),
        ("Porto", "Aveiro", 75),
        ("Aveiro", "Coimbra", 65),
        ("Coimbra", "Lisbon", 200),
        ("Lisbon", "Setubal", 50),
        ("Lisbon", "Evora", 130),
        ("Evora", "Faro", 220),
        ("Coimbra", "Viseu", 90),
        ("Viseu", "Braganca", 160),
        ("Lisbon", "Faro", 280),
    ]
    g.add_weighted_edges_from(edges, weight="weight")
    return g


def visualize_graph_map_like(g: nx.Graph) -> None:
    pos = {n: (g.nodes[n]["lon"], g.nodes[n]["lat"]) for n in g.nodes}

    plt.figure(figsize=(7, 9))
    nx.draw_networkx(
        g,
        pos=pos,
        with_labels=True,
        node_size=900,
        font_size=9,
        width=2,
    )
    edge_labels = nx.get_edge_attributes(g, "weight")
    nx.draw_networkx_edge_labels(g, pos=pos, edge_labels=edge_labels, font_size=8)

    plt.title("Portugal Cities Graph (weighted)")
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def dijkstra_heap(g: nx.Graph, start: str) -> Dict[str, Tuple[float, List[str]]]:
    """
    Алгоритм Дейкстри з використанням бінарної купи (heapq).
    Повертає: {vertex: (distance, path_from_start)}
    """
    distances: Dict[str, float] = {v: float("inf") for v in g.nodes}
    previous: Dict[str, Optional[str]] = {v: None for v in g.nodes}
    distances[start] = 0.0

    heap: List[Tuple[float, str]] = [(0.0, start)]  # (dist, vertex)

    while heap:
        cur_dist, u = heapq.heappop(heap)

        # Пропускаємо застарілий запис у купі
        if cur_dist > distances[u]:
            continue

        for v in g.neighbors(u):
            w = g[u][v]["weight"]
            new_dist = cur_dist + w

            if new_dist < distances[v]:
                distances[v] = new_dist
                previous[v] = u
                heapq.heappush(heap, (new_dist, v))

    # Відновлення шляхів
    result: Dict[str, Tuple[float, List[str]]] = {}
    for target in g.nodes:
        if distances[target] == float("inf"):
            result[target] = (float("inf"), [])
            continue

        path: List[str] = []
        cur: Optional[str] = target
        while cur is not None:
            path.append(cur)
            cur = previous[cur]
        path.reverse()

        result[target] = (distances[target], path)

    return result


def print_shortest_paths(results: Dict[str, Tuple[float, List[str]]], start: str) -> None:
    print(f"\n=== Дейкстра (бінарна купа): найкоротші шляхи від '{start}' ===\n")

    items = list(results.items())
    items = [(v, dp) for v, dp in items if v != start and dp[0] != float("inf")]
    items.sort(key=lambda x: x[1][0])

    for v, (dist, path) in items:
        print(f"-> {v:10s}: distance={dist:6.1f}, path={path}")


def main() -> None:
    g = build_portugal_graph()

    print("Вершини графа:")
    print(", ".join(sorted(g.nodes)))
    print(f"\nКількість вершин: {g.number_of_nodes()}")
    print(f"Кількість ребер:  {g.number_of_edges()}")

    start = input("\nВкажіть початкову вершину (наприклад Braga): ").strip()
    if start not in g.nodes:
        print("Помилка: такої вершини немає у графі.")
        return

    results = dijkstra_heap(g, start)
    print_shortest_paths(results, start)

    show_graph = input("\nПоказати граф (y/n)? ").strip().lower()
    if show_graph == "y":
        visualize_graph_map_like(g)


if __name__ == "__main__":
    main()
