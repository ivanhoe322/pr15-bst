from bst import BinarySearchTree


def main() -> None:
    tree = BinarySearchTree()

    print("== Insert ==")
    tree.insert(5, "a")
    tree.insert(3, "b")
    tree.insert(7, "c")
    tree.insert(4, "d")
    print("height:", tree.height())
    print("balanced:", tree.is_balanced())

    print("\n== Search ==")
    print("search 5:", tree.search(5))
    print("search 10:", tree.search(10))

    print("\n== Delete ==")
    tree.delete(3)
    print("search 3 after delete:", tree.search(3))
    print("height after delete:", tree.height())
    print("balanced after delete:", tree.is_balanced())


if __name__ == "__main__":
    main()