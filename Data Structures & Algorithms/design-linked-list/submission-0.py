class LNode:
    def __init__(self, val):
        self.val = val
        self.next = None

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index: int) -> int:
        i = 0
        if index < 0 or index >= self.size:
            return -1
        temp = self.head
        while temp and i < index:
            i += 1
            temp = temp.next
        return temp.val

    def addAtHead(self, val: int) -> None:
        temp = LNode(val)

        temp.next = self.head
        self.head = temp
        self.size += 1


    def addAtTail(self, val: int) -> None:
        cur = LNode(val)
        temp = self.head

        if not self.head:
            self.head = cur
            self.size += 1
            return
        while temp.next:
            temp = temp.next
        
        temp.next = cur

        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        i = 0
        
        temp = self.head
        if index == 0:
            self.addAtHead(val)
            self.size += 1
            return
        if index < 0 or index > self.size:
            return
        while temp and i < index - 1:
            temp = temp.next
            i += 1
        
        temptemp = temp.next
        temp.next = LNode(val)
        temp.next.next = temptemp
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        i = 0
        temp = self.head
        if index < 0 or index >= self.size:
            return
        while temp and i < index - 1:
            temp = temp.next
            i += 1
        
        temp.next = temp.next.next
        self.size -= 1

# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)