
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val        
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        rep = set()
        a = head

        while a is not None and a not in rep:
            rep.add(a)
            a = a.next

        return a is not None



list1 = ListNode(1)
list1.next = ListNode(2)
list1.next.next = ListNode(4)
list1.next.next.next = list1.next


solution = Solution()
result = solution.hasCycle(list1)


print(result)
