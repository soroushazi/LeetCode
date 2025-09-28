from collections import deque
import threading
import time

class Queue:
    def __init__(self):
        self.buffer = deque()

    def enqueue(self, data):
        self.buffer.appendleft(data)
    
    def dequeu(self):
        while self.size() != 0:
            return self.buffer.pop()

    def is_empty(self):
        return len(self.buffer) == 0
    
    def size(self):
        return len(self.buffer)


food_order_queue = Queue()

def place_order(queue, orders):
    time.sleep(0.5)
    for order in orders:
        queue.enqueue(order)
        print(f'Received an order for {order['food']} from {order['name']}')

def serve_order(queue):
    while True:
        time.sleep(2)
        served_order = queue.dequeu()
        served_order_food = served_order['food']
        served_order_name = served_order['name']
        print(f'{served_order_food} was served to {served_order_name}')

        if queue.size() == 0:
            break

if __name__ == '__main__':

    queue = Queue()
    orders = [
        {'food': 'pizza', 'name': 'Mamad'},
        {'food': 'Kabab', 'name': 'Taghi'},
        {'food': 'Gheimeh', 'name': 'Naghi'},
        {'food': 'Ghormeh', 'name': 'Jafar'},
        {'food': 'Khiar', 'name': 'Asghar'},
        {'food': 'Mast', 'name': 'Farhad'},
    ]
    placing_orders_thread = threading.Thread(target=place_order, args=(food_order_queue, orders))
    serving_orders_thread = threading.Thread(target=serve_order, args=(food_order_queue, ))

    placing_orders_thread.start()
    serving_orders_thread.start()
