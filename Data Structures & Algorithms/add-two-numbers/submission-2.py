
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode(-1)
        curr = dummy
        c1 = l1
        c2 = l2
        carry = 0
        while c1 or c2 or carry:
            v1 = c1.val if c1 else 0
            v2 = c2.val if c2 else 0
            total = v1 + v2 + carry

            digit = total % 10
            carry = total // 10

            curr.next = ListNode(digit)
            curr = curr.next

            if c1:
                c1 = c1.next

            if c2:
                c2 = c2.next

        return dummy.next


l1 = ListNode(1)
l1.next = ListNode(2)
l1.next.next = ListNode(3)

l2 = ListNode(4)
l2.next = ListNode(5)
l2.next.next = ListNode(6)



solution = Solution()
result = solution.addTwoNumbers(l1,l2)

while result:
    print(result.val, end = "->")
    result = result.next

print("None")