from avltree import AVLTree

if __name__ == "__main__":
    avl_tree = AVLTree()
    node = None
    keys = [10, 20, 30, 25, 28, 27, -1, 34, 48, 5, 6, 4]

    for key in keys:
        node = avl_tree.insert(node, key)
        print("-----------------------------------")
        print("Inserted:", key)

    print(node)
    print("SUM:", avl_tree.get_sum(node))
    print("MAX:", avl_tree.max_value_node(node).key)
    print("MIN:", avl_tree.min_value_node(node).key)

    keys_to_delete = [25, 48, -1]
    for key in keys_to_delete:
        avl_tree.delete_node(node, key)
        print("-----------------------------------")
        print("Deleted:", key)
        print(node)
        print("SUM:", avl_tree.get_sum(node))
        print("MAX:", avl_tree.max_value_node(node).key)
        print("MIN:", avl_tree.min_value_node(node).key)
