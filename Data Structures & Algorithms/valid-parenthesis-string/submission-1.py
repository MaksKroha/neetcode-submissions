from collections import deque


class Solution:
    def checkValidString(self, s: str) -> bool:
        # indexes of stars
        stars_queue = deque()
        open_stack = []

        for i, letter in enumerate(s):
            if letter == "(":
                open_stack.append(i)
            elif letter == ")":
                if len(open_stack) == 0:
                    if len(stars_queue) == 0:
                        return False
                    else:
                        stars_queue.popleft()
                else:
                    open_stack.pop()
            else:
                stars_queue.append(i)

        for i in range(len(open_stack) - 1, -1, -1):
            if len(stars_queue) == 0:
                return False 

            star_idx = stars_queue.pop()
            if open_stack[i] > star_idx:
                return False

        return True
