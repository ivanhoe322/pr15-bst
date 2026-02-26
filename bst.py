from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class TreeNode:
    key: int
    value: Any
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None


class BinarySearchTree:
    def __init__(self) -> None:
        self.root: Optional[TreeNode] = None

    def insert(self, key: int, value: Any) -> None:
        if self.root is None:
            self.root = TreeNode(key, value)
            return

        current = self.root
        while True:
            if key == current.key:
                current.value = value
                return
            elif key < current.key:
                if current.left is None:
                    current.left = TreeNode(key, value)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = TreeNode(key, value)
                    return
                current = current.right

    def search(self, key: int) -> Optional[Any]:
        current = self.root
        while current is not None:
            if key == current.key:
                return current.value
            if key < current.key:
                current = current.left
            else:
                current = current.right
        return None

    def delete(self, key: int) -> None:
        def min_node(node: TreeNode) -> TreeNode:
            current = node
            while current.left is not None:
                current = current.left
            return current

        def _delete(node: Optional[TreeNode], key_to_delete: int) -> Optional[TreeNode]:
            if node is None:
                return None

            if key_to_delete < node.key:
                node.left = _delete(node.left, key_to_delete)
                return node
            if key_to_delete > node.key:
                node.right = _delete(node.right, key_to_delete)
                return node

            # key найден: удаляем этот node
            if node.left is None and node.right is None:
                return None
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            # два ребёнка: берём successor (минимум справа)
            successor = min_node(node.right)
            node.key = successor.key
            node.value = successor.value
            node.right = _delete(node.right, successor.key)
            return node

        self.root = _delete(self.root, key)
        

    def height(self) -> int:
        def _h(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0
            return 1 + max(_h(node.left), _h(node.right))

        return _h(self.root)

    def is_balanced(self) -> bool:
        def check(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0

            left_height = check(node.left)
            if left_height == -1:
                return -1

            right_height = check(node.right)
            if right_height == -1:
                return -1

            if abs(left_height - right_height) > 1:
                return -1

            return 1 + max(left_height, right_height)

        return check(self.root) != -1