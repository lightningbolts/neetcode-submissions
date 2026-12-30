class ListNode():
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:
    def __init__(self, capacity: int):
        self.d = {} # {k: node}
        self.c = capacity
        self.dummy_f = ListNode()
        self.dummy_b = ListNode()
        self.dummy_f.next = self.dummy_b
        self.dummy_b.prev = self.dummy_f

    def move_node(self, node: ListNode):
        prev_temp = node.prev
        next_temp = node.next
        first_temp = self.dummy_f.next
        if self.dummy_f != prev_temp:
            prev_temp.next = next_temp
            next_temp.prev = prev_temp
            # add node to front
            self.dummy_f.next = node
            node.prev = self.dummy_f
            first_temp.prev = node
            node.next = first_temp

    def get(self, key: int) -> int:
        if key not in self.d:
            return -1
        
        node = self.d[key]
        self.move_node(node)

        return node.val[1]

    def put(self, key: int, value: int) -> None:
        if key in self.d:
            node = self.d[key]
            self.move_node(node)
            node.val[1] = value
        else:
            if len(self.d) >= self.c:
                # evict node from back
                temp = self.dummy_b.prev.prev
                del self.d[self.dummy_b.prev.val[0]]
                temp.next = self.dummy_b
                self.dummy_b.prev = temp

            # add node to front
            first_temp = self.dummy_f.next
            node = ListNode([key, value])
            self.dummy_f.next = node
            node.prev = self.dummy_f
            node.next = first_temp
            first_temp.prev = node

            self.d[key] = node
        
        # print(self.d)
