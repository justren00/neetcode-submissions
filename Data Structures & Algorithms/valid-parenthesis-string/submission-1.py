class Solution:
    def checkValidString(self, s: str) -> bool:
        """ 
        input: string with (, ), * 
        output: True if string is valid, False if not 
        brute force: try every possible value for * and 
        check if its valid. O(n!) [exponential]
        """ 
        left = []
        star = [] 

        for i, ch in enumerate(s):
            if ch == "(":
                left.append(i)
            elif ch == "*":
                star.append(i)
            else:
                if not left and not star:
                    return False 
                if left:
                    left.pop()
                else:
                    star.pop() 

        while left and star:
            if left.pop() > star.pop():
                return False 

        return not left 
        