from avltree import AVLTree

avl_tree = AVLTree()
node = None
keys = [10, 20, 30, 25, 28, 27, -1]

for key in keys:
    node = avl_tree.insert(node, key)
    print("-----------------------------------")
    print("Вставлено:", key)
    print(node)

# Delete
keys_to_delete = [10, 27]
for key in keys_to_delete:
    node = avl_tree.delete_node(node, key)
    print("-----------------------------------")
    print("Видалено:", key)
    print(node)
