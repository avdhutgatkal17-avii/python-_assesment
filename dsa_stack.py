# Stack class
class BrowserStack:

    def __init__(self):
        self.stack = []              # Create an empty stack
        self.removed = None          # Store last removed website


    # Q1. Push - Add a new website into the stack
    def push(self, website):

        self.stack.append(website)   # Add website at top
        print("Website added successfully!")


    # Q2. Display all visited websites
    def display(self):

        if len(self.stack) == 0:
            print("Stack is empty!")
            return

        print("\nVisited Websites:")

        # Display websites from top to bottom
        for website in reversed(self.stack):
            print(website)


    # Q3. Peek - Display top website without removing it
    def peek(self):

        if len(self.stack) == 0:
            print("Stack is empty!")
            return

        print("Current Website:", self.stack[-1])


    # Q4. Pop - Remove the most recently visited website
    def pop(self):

        if len(self.stack) == 0:
            print("Stack is empty!")
            return

        self.removed = self.stack.pop()   # Remove top website

        print("Website removed:", self.removed)


    # Q5. Search for a particular website
    def search(self, website):

        if website in self.stack:
            print("Website found:", website)
        else:
            print("Website not found!")


    # Q6. Count total websites in history
    def count(self):

        print("Total Websites:", len(self.stack))


    # Q7. Check whether stack is empty
    def is_empty(self):

        if len(self.stack) == 0:
            print("Stack is empty!")
        else:
            print("Stack is not empty!")


    # Q8. Display the last removed website
    def display_removed(self):

        if self.removed is None:
            print("No website has been removed!")
        else:
            print("Last Removed Website:", self.removed)


    # Q9. Display bottom website
    def bottom(self):

        if len(self.stack) == 0:
            print("Stack is empty!")
            return

        print("Bottom Website:", self.stack[0])


# Main Program
b = BrowserStack()


# Q1. Push websites into stack
b.push("Google.com")
b.push("YouTube.com")
b.push("Instagram.com")
b.push("GitHub.com")


# Q2. Display all websites
b.display()


# Q3. Peek - Display top website
b.peek()


# Q4. Pop - Remove top website
b.pop()


# Q5. Search for a website
b.search("YouTube.com")


# Q6. Count total websites
b.count()


# Q7. Check whether stack is empty
b.is_empty()


# Q8. Display last removed website
b.display_removed()


# Q9. Display bottom website
b.bottom()