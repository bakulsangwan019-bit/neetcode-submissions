
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = x
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head):

        if head is None:
            return None

        mapping = {}
        curr = head


        while curr:
            mapping[curr] = Node(curr.val)
            curr = curr.next


        for i in mapping:
            if i.random is not None:
                mapping[i].random = mapping[i.random]

            if i.next is not None:
                mapping[i].next = mapping[i.next]

        return mapping[head]
