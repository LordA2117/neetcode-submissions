class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_state = Counter(t)
        state = Counter()

        start = 0
        matched = 0

        res = (0, 0)
        found = False

        for end in range(len(s)):
            char = s[end]
            state[char] += 1

            if char in t_state and state[char] <= t_state[char]:
                matched += 1

            while matched == len(t):
                if not found or (end - start + 1) < res[1] - res[0] + 1:
                    res = (start, end)
                    found = True

                c = s[start]
                if c in t_state and state[c] <= t_state[c]:
                    matched -= 1
                state[c] -= 1
                start += 1

        return "" if not found else s[res[0] : res[1] + 1]