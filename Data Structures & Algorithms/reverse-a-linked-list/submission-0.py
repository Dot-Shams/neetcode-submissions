# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #looking at a singly linked list

        prev, curr = None, head #chained assignment. Prev will be a null object that's linked to 1(curr)

        while curr: #while the current head aka, while the pointer is in position
            temp = curr.next #
            curr.next = prev #you're 
            prev = curr
            curr = temp
        return prev

        #this code is moving things backward. 