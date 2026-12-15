class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for char in s:
            if char != "]":
                stack.append(char)
            else:
                repeat_char = ""
                while stack and stack[-1] != "[":
                    repeat_char = stack.pop() + repeat_char
                stack.pop() # remove "["

                repeat_num = ""
                while stack and stack[-1].isdigit():
                    repeat_num = stack.pop() + repeat_num
                
                stack.append(repeat_char * int(repeat_num))
        return ''.join(stack)