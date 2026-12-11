from collections import deque
class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q = deque()
        for i in range(len(tickets)):
            q.append(i)
        time = 0
        while q:
            x = q.popleft()
            tickets[x] -= 1
            time += 1
            if tickets[x] >0:
                q.append(x)
            if x == k and tickets[x] == 0:
                return time
            
        