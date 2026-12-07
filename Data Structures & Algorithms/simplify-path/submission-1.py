class Solution:
    def simplifyPath(self, path: str) -> str:
        arr = path.split('/')
        stack = []
        
        for element in arr:
            if element == "" or (not stack and element == "..") or element == ".":
                continue
            elif stack and element == "..":
                stack.pop()
            else:
                stack.append(element)
        return "/"+ "/".join(stack)

        