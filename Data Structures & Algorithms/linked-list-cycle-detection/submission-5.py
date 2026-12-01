
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val        
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        s = head
        f = head

        while f is not None and f.next is not None:
            
            
            f = f.next.next
            s = s.next

            if s == f:
                return True
        return False



list1 = ListNode(1)
list1.next = ListNode(2)
list1.next.next = ListNode(4)
list1.next.next.next = list1.next


solution = Solution()
result = solution.hasCycle(list1)


print(result)
