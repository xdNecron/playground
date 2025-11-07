from typing import Optional


class Node:
    def __init__(self, value: int) -> None:
        self.value = value
        self.children: dict[int, Node] = {}

    def __str__(self) -> str:
        return f"({self.value}, {self.children})"

    def get(self) -> int:
        return self.value

    def set(self, value: int) -> None:
        self.value = value

    def add_child(self, child: 'Node') -> None:

        if isinstance(child, Node):
            self.children[child.value] = child
            return

        raise TypeError("child must be of type Node")

    def remove_child(self, child_key: int) -> 'Node | None':
        return self.children.pop(child_key, None)


class Tree:
    def __init__(self, root: Optional[Node] = None) -> None:
        self.root: Node | None = root

    def __str__(self) -> str:
        return str(self.levels_v())

    def set_root(self, new_root: Node | None) -> None:
        self.root = new_root

    def levels_v(self) -> list[list[int]]:

        if self.root is None:
            return []

        res: list[list[int]] = [[self.root.value]]
        level = list(self.root.children.values())
        next_level = []

        while len(level) > 0:
            res.append([])

            for i in level:
                for j in i.children.values():
                    next_level.append(j)

                res[-1].append(i.value)

            level = next_level
            next_level = []

        return res

    def levels_n(self) -> list[list[Node]]:

        if self.root is None:
            return []

        res: list[list[Node]] = [[self.root]]
        level = list(self.root.children.values())
        next_level = []

        while len(level) > 0:
            res.append([])

            for i in level:
                for j in i.children.values():
                    next_level.append(j)

                res[-1].append(i)

            level = next_level
            next_level = []

        return res


def main():
    n0 = Node(0)
    n1 = Node(1)
    n2 = Node(2)
    n3 = Node(3)
    n4 = Node(4)

    tree = Tree(n0)
    n0.add_child(n1)
    n0.add_child(n2)
    n1.add_child(n3)
    n2.add_child(n4)

    print(tree)


if __name__ == "__main__":
    main()
