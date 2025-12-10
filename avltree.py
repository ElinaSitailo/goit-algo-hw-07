from avlnode import AVLNode


class AVLTree:
    """Class representing an AVL tree."""

    def __init__(self):
        self.root = None

    def get_height(self, node):
        """Get height of the given node."""
        if not node:
            return 0
        return node.height

    def get_balance(self, node):
        """Get balance factor of the given node."""
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def left_rotate(self, z):
        """Perform left rotation on the given node."""
        y = z.right
        z_right_left = y.left

        y.left = z
        z.right = z_right_left

        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y

    def right_rotate(self, y):
        """Perform right rotation on the given node."""
        x = y.left
        y_left_right = x.right

        x.right = y
        y.left = y_left_right

        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))

        return x

    def min_value_node(self, node):
        """Get the node with the smallest key in the subtree rooted with given node."""
        current = node
        while current.left is not None:
            current = current.left
        return current

    def max_value_node(self, node):
        """Find the node with the maximum key in the subtree rooted with given node."""
        current = node
        while current.right is not None:
            current = current.right
        return current

    def get_sum(self, node):
        """Calculate the sum of all keys in the subtree rooted with given node."""
        if node is None:
            return 0
        return node.key + self.get_sum(node.left) + self.get_sum(node.right)

    def insert(self, root, key):
        """Insert a node with given key into AVL tree and return new root."""
        if not root:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        else:
            return root

        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))
        balance = self.get_balance(root)

        if balance > 1:
            if key < root.left.key:
                return self.right_rotate(root)
            else:
                root.left = self.left_rotate(root.left)
                return self.right_rotate(root)

        if balance < -1:
            if key > root.right.key:
                return self.left_rotate(root)
            else:
                root.right = self.right_rotate(root.right)
                return self.left_rotate(root)

        return root

    def delete_node(self, root, key):
        """Delete a node with given key from AVL tree and return new root."""
        if not root:
            return root

        if key < root.key:
            root.left = self.delete_node(root.left, key)
        elif key > root.key:
            root.right = self.delete_node(root.right, key)
        else:
            if root.left is None:
                temp = root.right
                root = None
                return temp
            elif root.right is None:
                temp = root.left
                root = None
                return temp

            temp = self.min_value_node(root.right)
            root.key = temp.key
            root.right = self.delete_node(root.right, temp.key)

        if root is None:
            return root

        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))

        balance = self.get_balance(root)

        if balance > 1:
            if self.get_balance(root.left) >= 0:
                return self.right_rotate(root)
            else:
                root.left = self.left_rotate(root.left)
                return self.right_rotate(root)
        if balance < -1:
            if self.get_balance(root.right) <= 0:
                return self.left_rotate(root)
            else:
                root.right = self.right_rotate(root.right)
                return self.left_rotate(root)
        return root
