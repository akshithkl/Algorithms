class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None

head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)

print(head.val)            # 1
print(head.next.val)       # 2
print(head.next.next.val)  # 3
