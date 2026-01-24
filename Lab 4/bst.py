class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self, root_value=None):
        if root_value is None:
            self.root = None
        else:
            self.root = Node(root_value)

    def insert(self, current_node, value):
        if value < current_node.value:
            if current_node.left is None:
                current_node.left = Node(value)
            else:
                self.insert(current_node.left, value)
                
        else:
            if current_node.right is None:
                current_node.right = Node(value)
            else:
                self.insert(current_node.right, value)
                
    def inorder_traversal(self, node):
        res = []
        if node:
            res = self.inorder_traversal(node.left)
            res.append(node.value)
            res = res + self.inorder_traversal(node.right)
        return res
    
    def preorder_traversal(self, node):
        res = []
        if node:
            res.append(node.value)
            res = res + self.preorder_traversal(node.left)
            res = res + self.preorder_traversal(node.right)
        return res
    
    def postorder_traversal(self, node):
        res = []
        if node:
            res = self.postorder_traversal(node.left)
            res = res + self.postorder_traversal(node.right)
            res.append(node.value)
        return res
    
    def build_pre_in(self, preorder, inorder):
        if not preorder or not inorder:
            return None
        
        root_value = preorder[0]
        root = Node(root_value)
        
        split = inorder.index(root_value)
        root.left = self.build_pre_in(preorder[1:split+1], inorder[:split])
        root.right = self.build_pre_in(preorder[split+1:], inorder[split+1:])
        
        return root
    
    def build_post_in(self, postorder, inorder):
        if not postorder or not inorder:
            return None
        
        root_value = postorder[-1]
        root = Node(root_value)
        
        split = inorder.index(root_value)
        root.left = self.build_post_in(postorder[:split], inorder[:split])
        root.right = self.build_post_in(postorder[split:-1], inorder[split+1:])
        
        return root
    
    def print_tree(self, node, padding=0):
        if node is not None:
            self.print_tree(node.right, padding + 1)
            print(f"{' ' * 4 * padding} -> {node.value}")
            self.print_tree(node.left, padding + 1)
    
    
        