class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        total = 0
        need = tickets[k]

        for i in range(len(tickets)):

            if i <= k:
                total += min(tickets[i], need)

            else:
                total += min(tickets[i], need - 1)

        return total