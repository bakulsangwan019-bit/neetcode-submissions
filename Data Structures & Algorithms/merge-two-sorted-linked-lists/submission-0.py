
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(-1)
        c = dummy
        a = list1
        b = list2


        while a is not None and b is not None:
            if a.val <= b.val:
                c.next = a
                a = a.next
                c = c.next
            else:
                c.next = b
                b = b.next
                c = c.next

        if a is not None:
            c.next = a
        else:
            c.next = b

        return dummy.next




list1 = ListNode(1)
list1.next = ListNode(2)
list1.next.next = ListNode(4)


list2 = ListNode(1)
list2.next = ListNode(3)
list2.next.next = ListNode(5)




solution = Solution()
result = solution.mergeTwoLists(list1, list2)



while result:
    print(result.val, end=" -> ")
    result = result.next

print("None")
