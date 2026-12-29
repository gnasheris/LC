# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        if head:
            while head and head.val == val:
                head = head.next
            current_node = head
            
            while current_node and current_node.next:
                next_node = current_node.next
                if next_node.val == val:
                    current_node.next = next_node.next
                else:
                    current_node = next_node
        else:
            return None
        
        return head 
        

        
        