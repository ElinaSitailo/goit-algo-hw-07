class AVLNode:
    """Class representing a node in an AVL tree."""

    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

    def __str__(self, level=0, prefix="Root: "):
        """String representation of the AVL tree for visualization."""
        ret = "\t" * level + prefix + str(self.key) + "\n"

        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")

        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")

        return ret
