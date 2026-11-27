
# ==========================================
# SINGLY LINKED LIST
# ==========================================

class SinglyNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def is_empty(self):
        return self.head is None

    def __len__(self):
        return self.size

    def prepend(self, data):
        new_node = SinglyNode(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def append(self, data):
        new_node = SinglyNode(data)

        if self.is_empty():
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

        self.size += 1

    def insert_at(self, index, data):
        if index < 0 or index > self.size:
            raise IndexError("Index out of range")

        if index == 0:
            self.prepend(data)
            return

        new_node = SinglyNode(data)
        current = self.head

        for _ in range(index - 1):
            current = current.next

        new_node.next = current.next
        current.next = new_node
        self.size += 1

    def search(self, data):
        current = self.head
        index = 0

        while current:
            if current.data == data:
                return index

            current = current.next
            index += 1

        return -1

    def get(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Index out of range")

        current = self.head

        for _ in range(index):
            current = current.next

        return current.data

    def remove(self, data):
        if self.is_empty():
            return False

        if self.head.data == data:
            self.head = self.head.next
            self.size -= 1
            return True

        current = self.head

        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self.size -= 1
                return True

            current = current.next

        return False

    def delete_at(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Index out of range")

        if index == 0:
            removed_data = self.head.data
            self.head = self.head.next
            self.size -= 1
            return removed_data

        current = self.head

        for _ in range(index - 1):
            current = current.next

        removed_data = current.next.data
        current.next = current.next.next
        self.size -= 1

        return removed_data

    def reverse(self):
        previous = None
        current = self.head

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        self.head = previous

    def to_list(self):
        result = []
        current = self.head

        while current:
            result.append(current.data)
            current = current.next

        return result

    def display(self):
        if self.is_empty():
            print("Empty linked list")
        else:
            print(" -> ".join(map(str, self.to_list())) + " -> None")


# ==========================================
# DOUBLY LINKED LIST
# ==========================================

class DoublyNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.previous = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def is_empty(self):
        return self.head is None

    def __len__(self):
        return self.size

    def prepend(self, data):
        new_node = DoublyNode(data)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.previous = new_node
            self.head = new_node

        self.size += 1

    def append(self, data):
        new_node = DoublyNode(data)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.previous = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def insert_at(self, index, data):
        if index < 0 or index > self.size:
            raise IndexError("Index out of range")

        if index == 0:
            self.prepend(data)
            return

        if index == self.size:
            self.append(data)
            return

        current = self.head

        for _ in range(index):
            current = current.next

        new_node = DoublyNode(data)
        previous_node = current.previous

        new_node.previous = previous_node
        new_node.next = current
        previous_node.next = new_node
        current.previous = new_node

        self.size += 1

    def search(self, data):
        current = self.head
        index = 0

        while current:
            if current.data == data:
                return index

            current = current.next
            index += 1

        return -1

    def get(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Index out of range")

        if index < self.size // 2:
            current = self.head
            for _ in range(index):
                current = current.next
        else:
            current = self.tail
            for _ in range(self.size - 1 - index):
                current = current.previous

        return current.data

    def remove(self, data):
        current = self.head

        while current:
            if current.data == data:
                if current.previous:
                    current.previous.next = current.next
                else:
                    self.head = current.next

                if current.next:
                    current.next.previous = current.previous
                else:
                    self.tail = current.previous

                self.size -= 1
                return True

            current = current.next

        return False

    def delete_at(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Index out of range")

        if index == 0:
            removed_data = self.head.data
            self.head = self.head.next

            if self.head:
                self.head.previous = None
            else:
                self.tail = None

            self.size -= 1
            return removed_data

        if index == self.size - 1:
            removed_data = self.tail.data
            self.tail = self.tail.previous
            self.tail.next = None
            self.size -= 1
            return removed_data

        current = self.head

        for _ in range(index):
            current = current.next

        removed_data = current.data
        current.previous.next = current.next
        current.next.previous = current.previous

        self.size -= 1
        return removed_data

    def reverse(self):
        current = self.head

        while current:
            current.next, current.previous = current.previous, current.next
            current = current.previous

        self.head, self.tail = self.tail, self.head

    def to_list(self):
        result = []
        current = self.head

        while current:
            result.append(current.data)
            current = current.next

        return result

    def to_reverse_list(self):
        result = []
        current = self.tail

        while current:
            result.append(current.data)
            current = current.previous

        return result

    def display(self):
        if self.is_empty():
            print("Empty linked list")
        else:
            print(" <-> ".join(map(str, self.to_list())) + " <-> None")
