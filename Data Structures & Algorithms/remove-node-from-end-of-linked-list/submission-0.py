class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head, n):


        count = 0
        curr = head

        while curr:
            count += 1
            curr = curr.next


        targ = count - n


        if targ == 0:
            return head.next


        curr = head
        prev = None
        trav = 0

        while curr:

            if trav == targ:
                prev.next = curr.next
                return head

            prev = curr
            curr = curr.next
            trav += 1

        return head



head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)

n = 2






sol = Solution()
result = sol.removeNthFromEnd(head, n)


while result:
    print(result.val, end=" -> ")
    result = result.next

print("None")
        