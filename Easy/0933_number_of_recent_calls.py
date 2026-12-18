# https://leetcode.com/problems/number-of-recent-calls

from collections import deque

class RecentCounter:

    LOOKBACK = 3000

    def __init__(self):
        """
        Initializes object with a requests queue. 
        Each request entry is the timestamp in milliseconds that is was received.
        """
        self.requests = deque([])        

    def ping(self, t: int) -> int:
        """
        Adds the request to the queue and removes
        requests that are more than LOOKBACK seconds in the past
        """
        self.requests.append(t)

        while self.requests and self.requests[0] < t - self.LOOKBACK:
            self.requests.popleft()

        return len(self.requests)


# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)
