# Binary Search Tree 
# Online Examination Result Management- An examination department stores student examination scores in a BST. Each score is inserted as a node.
# Tasks:
# 1.	Insert the following examination scores out of 100 into the BST. 
# 45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98
# 2.	Display scores in ascending order.

class Node:
    def __init__(self,value):
        self.left=None
        self.right=None
        self.data=value

class Exam:
    def __init__(self):
        self.root=None

    def insert(self,new_node):
        if self.root is None:
            self.root=new_node

        else:
            temp=self.root
            while True:
                if new_node.data<temp.data:
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right

    def inorder(self,root):
        if root is None:
            return 
        else:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)

# 3.	Find the highest and lowest scores.
    def minmax(self):
        temp=self.root
        while temp.left: 
            temp=temp.left
        print("\n\nlowest score is : ",temp.data)

        temp=self.root
        while temp.right:
            temp=temp.right
        print("highest score is : ",temp.data)

# 4.	Count the number of students scoring above 50.
# 5.	Search for a particular score.
    def search(self,key):
        temp=self.root
        while True:
            if temp.data==key:
                return True
            elif key<temp.data:
                temp=temp.left
            else:
                temp=temp.right
        return False

    def delete(self, root, value):
        if root is None:
            return root

        if value < root.data:
            root.left = self.delete(root.left, value)

        elif value > root.data:
            root.right = self.delete(root.right, value)

        else:
            # Case 1: No left child
            if root.left is None:
                return root.right

            # Case 2: No right child
            elif root.right is None:
                return root.left

            # Case 3: Two children
            succ = self.get(root.right)
            root.data = succ.data
            root.right = self.delete(root.right, succ.data)

        return root

    def get(self, temp):
        while temp.left is not None:
            temp = temp.left

        return temp
    

# 7.	Find the average of all scores.
    def average(self):
        total = 0
        count = 0

        def calculate(root):
            nonlocal total,count

            if root is None:
                return

            calculate(root.left)

            total = total + root.data
            count = count + 1

            calculate(root.right)

        calculate(self.root)

        avg = total / count
        print("\nAverage Score:", avg)


    
# 45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98
e1=Exam()
e1.insert(Node(45))
e1.insert(Node(78))
e1.insert(Node(32))
e1.insert(Node(89))
e1.insert(Node(56))
e1.insert(Node(92))
e1.insert(Node(67))
e1.insert(Node(34))
e1.insert(Node(85))
e1.insert(Node(73))
e1.insert(Node(61))
e1.insert(Node(98))

print("Ascending Order : ")
e1.inorder(e1.root)

e1.minmax()

if e1.search(45):
    print("score is present")
else:
    print("Score is not present")

e1.average()

e1.root = e1.delete(e1.root, 67)

print("\nAfter deleting 67:")
e1.inorder(e1.root)
