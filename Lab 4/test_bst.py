from bst import BST, Node

print("===== BST Insertion =====\n")
bst1 = BST(10)
for val in [5, 15, 2, 7]:
    bst1.insert(bst1.root, val)
    
bst1.print_tree(bst1.root)


print("\n===== BST Building =====\n")
preorder = [10, 5, 2, 7, 15]
inorder = [2, 5, 7, 10, 15]
postorder = [2, 7, 5, 15, 10]

print("\n===== BST Building from Preorder and Inorder =====\n")
bst2 = BST()
bst2.root = bst2.build_pre_in(preorder, inorder)
bst2.print_tree(bst2.root)

print("\n===== BST Building from Postorder and Inorder =====\n")
bst3 = BST()
bst3.root = bst3.build_post_in(postorder, inorder)
bst3.print_tree(bst3.root)

print("\n===== BST Traversal =====\n")
print("Inorder Traversal:", bst1.inorder_traversal(bst1.root))
print("Preorder Traversal:", bst1.preorder_traversal(bst1.root))
print("Postorder Traversal:", bst1.postorder_traversal(bst1.root))

