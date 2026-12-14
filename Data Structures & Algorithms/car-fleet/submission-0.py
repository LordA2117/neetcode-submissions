class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        position_speed_arr = list(zip(position, speed))  # position, speed
        position_speed_arr = sorted(position_speed_arr, key=lambda x: x[0], reverse=True)

        stack = []

        for car in position_speed_arr:
            time = (target - car[0]) / car[1]

            if not stack:
                stack.append(time)
                continue

            top = stack[-1]
            if time > top:
                stack.append(time)

        return len(stack)
            