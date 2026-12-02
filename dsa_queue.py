# Queue class
class BankQueue:

    def __init__(self):
        self.queue = []              # Create an empty queue
        self.served = None           # Store last served customer


    # Q1. Enqueue - Add customer at the rear
    def enqueue(self, cid, name):

        customer = [cid, name]

        self.queue.append(customer)  # Add customer at rear

        print("Customer added successfully!")


    # Q2. Display all waiting customers
    def display(self):

        if len(self.queue) == 0:
            print("Queue is empty!")
            return

        print("\n--- Waiting Customers ---")

        for customer in self.queue:
            print("Customer ID:", customer[0])
            print("Customer Name:", customer[1])
            print("-------------------")


    # Q3. Peek - Display front customer
    def peek(self):

        if len(self.queue) == 0:
            print("Queue is empty!")
            return

        customer = self.queue[0]     # First customer is at front

        print("Next Customer:")
        print("ID:", customer[0])
        print("Name:", customer[1])


    # Q4. Dequeue - Remove customer from front
    def dequeue(self):

        if len(self.queue) == 0:
            print("Queue is empty!")
            return

        self.served = self.queue.pop(0)  # Remove front customer

        print("Customer served successfully!")
        print("Served Customer:", self.served[1])


    # Q5. Search customer using Customer ID
    def search(self, cid):

        for customer in self.queue:

            if customer[0] == cid:
                print("Customer found!")
                print("ID:", customer[0])
                print("Name:", customer[1])
                return

        print("Customer not found!")


    # Q6. Count total waiting customers
    def count(self):

        print("Total Waiting Customers:", len(self.queue))


    # Q7. Check whether queue is empty
    def is_empty(self):

        if len(self.queue) == 0:
            print("Queue is empty!")
        else:
            print("Queue is not empty!")


    # Q8. Display last served customer
    def display_served(self):

        if self.served is None:
            print("No customer has been served!")
        else:
            print("Last Served Customer:")
            print("ID:", self.served[0])
            print("Name:", self.served[1])


    # Q9. Display front customer
    def display_front(self):

        if len(self.queue) == 0:
            print("Queue is empty!")
            return

        print("Front Customer:", self.queue[0][1])


    # Q10. Display rear customer
    def display_rear(self):

        if len(self.queue) == 0:
            print("Queue is empty!")
            return

        print("Rear Customer:", self.queue[-1][1])


# Main Program
q = BankQueue()


# Q1. Add customers (Enqueue)
q.enqueue(101, "Rahul")
q.enqueue(102, "Amit")
q.enqueue(103, "Sneha")
q.enqueue(104, "Priya")


# Q2. Display all waiting customers
q.display()


# Q3. Display next customer (Peek)
q.peek()


# Q4. Serve customer (Dequeue)
q.dequeue()


# Q5. Search customer using ID
q.search(103)


# Q6. Count total waiting customers
q.count()


# Q7. Check whether queue is empty
q.is_empty()


# Q8. Display last served customer
q.display_served()


# Q9. Display front customer
q.display_front()


# Q10. Display rear customer
q.display_rear()