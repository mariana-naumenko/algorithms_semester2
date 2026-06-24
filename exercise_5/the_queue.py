class TicketQueue:

    def __init__(self):
        self.queue = []

    def add_customer(self, name):
        self.queue.append(name)

    def serve_customer(self):
        if len(self.queue) == 0:
            return "No customers in line :)"

        return self.queue.pop(0)
    
office = TicketQueue()

office.add_customer("Mariana")
office.add_customer("Elahe")
office.add_customer("Taha")
office.add_customer("Aylin")

# show the queue
print(office.queue)

office.serve_customer()
office.serve_customer()

# show the queue after serving
print(office.queue)

