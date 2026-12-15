import heapq


class FreqStack:

    def __init__(self) -> None:
        self.stack = []
        self.freqs = {}
        self.index = -1

    def push(self, val: int) -> None:
        self.freqs[val] = self.freqs.get(val, 0) + 1
        self.index += 1
        heapq.heappush(self.stack, (-self.freqs[val], -self.index, val))
        return None

    def pop(self):
        freq, idx, val = heapq.heappop(self.stack)
        freq = -freq
        idx = -idx
        self.index -= 1
        self.freqs[val] -= 1
        return val


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()