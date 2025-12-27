import uuid
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="#0B2A4A"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / (2 ** layer)
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / (2 ** layer)
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)

    return graph


def build_nx_tree(root: Node):
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)
    colors = [n[1]["color"] for n in tree.nodes(data=True)]
    labels = {n[0]: n[1]["label"] for n in tree.nodes(data=True)}
    return tree, pos, colors, labels


def draw_tree_step(root: Node, title: str, fig, ax):
    ax.clear()
    tree, pos, colors, labels = build_nx_tree(root)
    ax.set_title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors, ax=ax)
    ax.axis("off")
    fig.canvas.draw()
    plt.pause(0.6)  # скорость анимации (можешь менять)


def hex_gradient(start_hex: str, end_hex: str, n: int):
    def hex_to_rgb(h):
        h = h.lstrip("#")
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)

    def rgb_to_hex(rgb):
        return "#{:02X}{:02X}{:02X}".format(rgb[0], rgb[1], rgb[2])

    sr, sg, sb = hex_to_rgb(start_hex)
    er, eg, eb = hex_to_rgb(end_hex)

    if n <= 1:
        return [rgb_to_hex((sr, sg, sb))]

    colors = []
    for i in range(n):
        t = i / (n - 1)
        r = int(sr + (er - sr) * t)
        g = int(sg + (eg - sg) * t)
        b = int(sb + (eb - sb) * t)
        colors.append(rgb_to_hex((r, g, b)))
    return colors


def collect_nodes_bfs(root: Node):
    order = []
    q = deque([root])
    while q:
        node = q.popleft()
        order.append(node)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return order


def reset_colors(root: Node, color="#0B2A4A"):
    q = deque([root])
    while q:
        node = q.popleft()
        node.color = color
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)


def bfs_visualize(root: Node, dark="#0B2A4A", light="#BFE9FF"):
    nodes_all = collect_nodes_bfs(root)
    palette = hex_gradient(dark, light, len(nodes_all))

    fig, ax = plt.subplots(figsize=(9, 5))
    plt.ion()  # интерактивный режим

    q = deque([root])
    i = 0
    while q:
        node = q.popleft()
        node.color = palette[i]
        i += 1

        draw_tree_step(root, f"BFS (обхід у ширину) — крок {i}", fig, ax)

        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)

    plt.ioff()
    plt.show()


def dfs_visualize(root: Node, dark="#0B2A4A", light="#BFE9FF"):
    nodes_all = collect_nodes_bfs(root)
    palette = hex_gradient(dark, light, len(nodes_all))

    fig, ax = plt.subplots(figsize=(9, 5))
    plt.ion()

    stack = [root]
    i = 0
    while stack:
        node = stack.pop()
        node.color = palette[i]
        i += 1

        draw_tree_step(root, f"DFS (обхід у глибину) — крок {i}", fig, ax)

        # pre-order: node -> left -> right (поэтому пушим right, потом left)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    plt.ioff()
    plt.show()


def build_sample_tree():
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root


def main():
    root = build_sample_tree()

    print("Оберіть обхід:")
    print("1 — BFS (в ширину, черга)")
    print("2 — DFS (в глибину, стек)")
    choice = input("Ваш вибір (1/2): ").strip()

    reset_colors(root)

    if choice == "1":
        bfs_visualize(root)
    elif choice == "2":
        dfs_visualize(root)
    else:
        print("Невірний вибір.")


if __name__ == "__main__":
    main()
