# Q1. Node class - Create a node to store marks
class Node:
    def __init__(self, marks):
        self.data = marks       # Store student marks
        self.left = None        # Address of left child
        self.right = None       # Address of right child


# BST class
class BST:

    def __init__(self):
        self.root = None        # Initially tree is empty


    # Q2. Insert marks into BST
    def insert(self, root, marks):

        if root is None:
            return Node(marks)  # Create new node

        if marks < root.data:
            root.left = self.insert(root.left, marks)

        elif marks > root.data:
            root.right = self.insert(root.right, marks)

        return root


    # Q3. Inorder Traversal (Left, Root, Right)
    def inorder(self, root):

        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)


    # Q4. Preorder Traversal (Root, Left, Right)
    def preorder(self, root):

        if root is not None:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)


    # Q5. Postorder Traversal (Left, Right, Root)
    def postorder(self, root):

        if root is not None:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")


    # Q6. Search for a particular score
    def search(self, root, marks):

        if root is None:
            return False

        if root.data == marks:
            return True

        elif marks < root.data:
            return self.search(root.left, marks)

        else:
            return self.search(root.right, marks)


    # Q7. Find minimum score
    def minimum(self, root):

        if root is None:
            return None

        while root.left is not None:
            root = root.left

        return root.data


    # Q8. Find maximum score
    def maximum(self, root):

        if root is None:
            return None

        while root.right is not None:
            root = root.right

        return root.data


    # Q9. Count total number of nodes
    def count_nodes(self, root):

        if root is None:
            return 0

        return (1 + self.count_nodes(root.left)
                  + self.count_nodes(root.right))


    # Q10. Count total leaf nodes
    def count_leaf(self, root):

        if root is None:
            return 0

        # Leaf node has no left and right child
        if root.left is None and root.right is None:
            return 1

        return (self.count_leaf(root.left)
                + self.count_leaf(root.right))


    # Q11. Count students scoring above 50
    def count_above_50(self, root):

        if root is None:
            return 0

        count = 0

        if root.data > 50:
            count = 1

        return (count
                + self.count_above_50(root.left)
                + self.count_above_50(root.right))


    # Q12. Delete a particular score
    def delete(self, root, marks):

        if root is None:
            return None

        if marks < root.data:
            root.left = self.delete(root.left, marks)

        elif marks > root.data:
            root.right = self.delete(root.right, marks)

        else:

            # Case 1: Node has no left child
            if root.left is None:
                return root.right

            # Case 2: Node has no right child
            elif root.right is None:
                return root.left

            # Case 3: Node has two children
            temp = root.right

            # Find smallest node in right subtree
            while temp.left is not None:
                temp = temp.left

            # Replace deleted node with inorder successor
            root.data = temp.data

            # Delete the duplicate successor node
            root.right = self.delete(root.right, temp.data)

        return root


    # Q13. Calculate average of all scores
    def average(self, root):

        if root is None:
            return 0

        # Find sum of left and right subtrees
        total = (root.data
                 + self.average(root.left)
                 + self.average(root.right))

        return total


# Main Program
b = BST()


# Q2. Insert all examination scores
scores = [45, 78, 32, 89, 56, 92,
          67, 34, 85, 73, 61, 98]

for marks in scores:
    b.root = b.insert(b.root, marks)

print("Scores inserted successfully!")


# Q3. Display Inorder Traversal
print("\nInorder Traversal:")
b.inorder(b.root)


# Q4. Display Preorder Traversal
print("\n\nPreorder Traversal:")
b.preorder(b.root)


# Q5. Display Postorder Traversal
print("\n\nPostorder Traversal:")
b.postorder(b.root)


# Q6. Search for a particular score
search_marks = 85

if b.search(b.root, search_marks):
    print("\n\nScore", search_marks, "found!")
else:
    print("\n\nScore", search_marks, "not found!")


# Q7. Find minimum score
print("Minimum Score:", b.minimum(b.root))


# Q8. Find maximum score
print("Maximum Score:", b.maximum(b.root))


# Q9. Count total nodes
print("Total Nodes:", b.count_nodes(b.root))


# Q10. Count total leaf nodes
print("Total Leaf Nodes:", b.count_leaf(b.root))


# Q11. Count students scoring above 50
print("Students scoring above 50:",
      b.count_above_50(b.root))


# Q13. Calculate average before deletion
total = b.average(b.root)
count = b.count_nodes(b.root)

if count > 0:
    print("Average Marks:", total / count)


# Q12. Delete score 67
b.root = b.delete(b.root, 67)

print("\nAfter deleting 67:")
b.inorder(b.root)