# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #用于记录进位
        carry = 0
        result = ListNode()
        tmp = result
        #都不空空就停
        while(l1 and l2):
            if (l1.val + l2.val + carry >= 10):
                tmp.next = ListNode((l1.val + l2.val + carry) % 10)
                carry = 1
            else:
                tmp.next = ListNode(l1.val + l2.val + carry)
                carry = 0
            tmp = tmp.next
            l1 = l1.next
            l2 = l2.next
        while(l1):
            if (l1.val + carry >= 10):
                tmp.next = ListNode((l1.val + carry) % 10)
                carry = 1
            else:
                tmp.next = ListNode(l1.val + carry)
                carry = 0
            tmp = tmp.next
            l1 = l1.next
        while(l2):
            if (l2.val + carry >= 10):
                tmp.next = ListNode((l2.val + carry) % 10)
                carry = 1
            else:
                tmp.next = ListNode(l2.val + carry)
                carry = 0
            tmp = tmp.next
            l2 = l2.next
        if(carry):
            tmp.next = ListNode(1)
        return result.next