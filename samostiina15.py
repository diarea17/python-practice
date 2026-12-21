"""Самостійна робота № 15: дерева та двійкове дерево пошуку (BST) — перевірка коректності."""

import random


class TreeNode:
    """Вузол двійкового дерева: значення, ліве та праве піддерево."""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def is_valid_bst(root):
    """Рекурсивно перевіряє, чи є дерево коректним двійковим деревом пошуку.

    Для кожного вузла значення має лежати строго між low та high:
    low < value < high. Для лівого піддерева верхня межа стає значенням вузла,
    для правого — нижня. Дублікати не допускаються. Час: O(N), пам'ять: O(h).
    """

    def check(node, low, high):
        if node is None:                       # базовий випадок: порожнє піддерево коректне
            return True
        if low is not None and node.value <= low:
            return False
        if high is not None and node.value >= high:
            return False
        return (check(node.left, low, node.value) and
                check(node.right, node.value, high))

    return check(root, None, None)


# ---------- допоміжні функції для перевірки ----------

def inorder(node):
    """Симетричний обхід: для BST дає строго зростаючу послідовність."""
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def random_tree(size, low=0, high=30):
    """Випадкове двійкове дерево (не обов'язково BST)."""
    if size == 0:
        return None
    left_size = random.randint(0, size - 1)
    return TreeNode(random.randint(low, high),
                    random_tree(left_size, low, high),
                    random_tree(size - 1 - left_size, low, high))


def main():
    # Приклад із завдання: Root=10, Left=5, Right=15
    tree = TreeNode(10, TreeNode(5), TreeNode(15))
    print("Дерево: Root=10, Left=5, Right=15")
    print("Чи є дерево коректним BST:", is_valid_bst(tree))

    # Граничні випадки
    assert is_valid_bst(None) is True                              # порожнє дерево
    assert is_valid_bst(TreeNode(1)) is True                       # один вузол
    assert is_valid_bst(TreeNode(10, TreeNode(15), None)) is False # лівий нащадок більший за корінь
    assert is_valid_bst(TreeNode(10, None, TreeNode(5))) is False  # правий нащадок менший за корінь
    assert is_valid_bst(TreeNode(10, TreeNode(10), None)) is False # дублікат

    # Типова пастка: кожен вузол правильний щодо свого батька, але не щодо предка
    trap = TreeNode(10, TreeNode(5), TreeNode(15, TreeNode(6), TreeNode(20)))
    assert is_valid_bst(trap) is False                             # 6 у правому піддереві кореня 10

    trap_left = TreeNode(10, TreeNode(5, None, TreeNode(12)), TreeNode(15))
    assert is_valid_bst(trap_left) is False                        # 12 у лівому піддереві кореня 10

    # Більше коректне дерево
    big = TreeNode(8,
                   TreeNode(3, TreeNode(1), TreeNode(6, TreeNode(4), TreeNode(7))),
                   TreeNode(10, None, TreeNode(14, TreeNode(13))))
    assert is_valid_bst(big) is True
    print("Граничні випадки та приклади: OK")

    # Порівняння з незалежною перевіркою (inorder строго зростає) на випадкових деревах
    valid_count = 0
    for _ in range(5000):
        root = random_tree(random.randint(0, 8))
        values = inorder(root)
        expected = all(a < b for a, b in zip(values, values[1:]))
        assert is_valid_bst(root) == expected
        valid_count += expected
    print(f"Перевірка на 5000 випадкових деревах: OK (коректних BST серед них: {valid_count})")


if __name__ == "__main__":
    main()
