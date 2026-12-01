# Practical Question – Stack (Book Stack Management System)
# Difficulty: Easy to Moderate

# Scenario:
# A library maintains a collection of books using a Stack data structure. Whenever a new book is added, it is placed at the top of the stack. The most recently added book is removed first.
# Develop a Python program using a Stack to manage books in a library.

# Requirements:
# 1. Create a Stack class with a constructor to initialize an empty stack.
class Stack:
    def __init__(self):
        self.stack=[]

# 2. Implement the following functions:

# 1. Push Book
# - Add a new book name at the top of the stack.
# - Display a success message after adding the book.
    def push(self,book):
        self.stack.append(book)
        print("Book added succefully")

# 2. Pop Book
# - Remove the top book from the stack.
# - Display the removed book name.
# - Handle the condition when the stack is empty.  
    def pop(self):
        if (self.stack)==0:
            print("Stack is empty")
            return
        remove=self.stack.pop()
        print("The removed book is : ",remove)


# 3. Peek Book
# - Display the top book without removing it.
# - Display an appropriate message if the stack is empty.
    def peek(self):
        if (self.stack)==0:
            print("Stack is empty")
            return
        print("The top element is : ",self.stack[-1])

# 4. Insert Book
# - Accept a book name and position from the user.
# - Insert the book at the specified position.
# - Handle invalid positions.
    def insert(self,position,book_name):
        if position<0:
            print("Invalid Position ")
            return 
        self.stack.insert(position,book_name)
        print("Book inserted succefully")

# 5. Delete Book
# - Accept a position from the user.
# - Delete the book at that position.
# - Display the deleted book name.
    def delete(self,position):
        if position<0:
            print("Invalid Position")
            return
        remove=self.stack.pop(position)
        print("element delete successfully")

# 6. Display All Books
# - Display all books from top to bottom.
# - Display a message if the stack is empty.
    def display(self):
        if (self.stack)==0:
            print("The stack is empty")
            return
        print("all stack elements : ")
        for i in range(len(self.stack)-1,-1,-1):
            print(self.stack[i],end=" ")

# 7. Search Book
# - Search for a particular book by its name.
# - Display whether the book is found or not.
    def search(self,book):
        if book in self.stack:
            print("Book Found")
        else:
            print("Book is not found")

    def count(self):
        count=len(self.stack)
        print("The total elements in stack are :",count)

# 3. Create a menu-driven program using a while loop.
# 4. Allow the user to perform operations until they select Exit.
obj = Stack()

while True:

    print("\n BOOK STACK MANAGEMENT ")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Insert")
    print("5. Delete")
    print("6. Display")
    print("7. Search")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        book = input("Enter Book Name: ")
        obj.push(book)

    elif choice == 2:

        obj.pop()

    elif choice == 3:

        obj.peek()

    elif choice == 4:

        position = int(input("Enter Position: "))
        book = input("Enter Book Name: ")
        obj.insert(position, book)

    elif choice == 5:

        position = int(input("Enter Position: "))
        obj.delete(position)

    elif choice == 6:

        obj.display()

    elif choice == 7:

        book = input("Enter Book Name to Search: ")
        obj.search(book)

    elif choice == 8:

        print("Thank you!")
        break