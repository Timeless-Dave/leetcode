# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        carry = 0
        #while loop as long as any of the lists aren't empty 
        #and also the carry, we add their values together, 
        #update the carry, and 
        #update the list. 
        #then when done, we return the list 
        #after the input lists are empty and there's no more carry

        tail = dummy
        while l1 or l2 or carry:
            if l1:
                a = l1.val
                l1=l1.next
            else:
                a=0
            if l2:
                b = l2.val
                l2=l2.next
            else:
                b=0
            
            total = a+b+carry
            carry = total //10
            tail.next = ListNode(total%10)
            tail = tail.next
            # if l1:
            #     l1=l1.next
            # if l2:
            #     l2=l2.next

        return dummy.next
