class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        node = Node(data, self.head)
        self.head = node

    def print(self):
        if self.head == None:
            print('The LinkedList is empty')
            return
        
        itr = self.head
        res = ''

        while itr:
            res += f'{itr.data} --> '
            itr = itr.next
        
        print(res)

    def get_length(self):
        itr = self.head

        cnt = 0
        while itr:
            cnt += 1
            itr = itr.next
        
        return cnt

    def insert_value(self, data, index):
        node = Node(data)
        itr = self.head

        if index < 0 or index > self.get_length():
            print('What kinda index is that?!')
            return

        if index == 0:
            self.insert_at_beginning(data)
            return

        cnt = 0
        while itr:
            if cnt == index - 1:
                node.next = itr.next
                itr.next = node
                break
            cnt += 1
    
    def insert_at_end(self, data):
        node = Node(data)

        if self.head == None:
            self.insert_at_beginning(data)
            return

        itr = self.head
        while itr:
            if itr.next == None:
                itr.next = node
                break
            
            itr = itr.next
    
    def remove_at(self, index):
        itr = self.head

        if index < 0 or index > self.get_length():
            print('What kinda index is that?!')

        cnt = 0
        while itr:
            if cnt == index - 1:
                itr.next = itr.next.next
                break
    
    def insert_values_from_array(self, arr):
        for el in arr:
            self.insert_at_end(el)

    def insert_after_value(self, data_after, data_to_insert):
        node = Node(data_to_insert)

        itr = self.head
        while itr:
            if itr.data == data_after:
                itr.next = node
                return
            itr = itr.next
        print('The value is not there homie')
    
    def remove_by_value(self, data):
        itr = self.head

        while itr:
            if itr.next.data == data:
                itr.next = itr.next.next
            itr = itr.next


if __name__ == '__main__':
    ll = LinkedList()
    ll.insert_values_from_array(['Pingoo', 'Bernie', 'Khanum Gol',
                                 'Ginger', 'Hapoo', 'Soul'])
    ll.insert_value('Maman Joojoo', 0)
    ll.insert_after_value('Soul', 'Baba Joojoo')
    ll.print()
