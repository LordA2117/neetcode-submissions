class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []
        for operand in operations:
            print(scores, operand)
            if operand == "+":
                scores.append(scores[-1] + scores[-2])
            elif operand == "C":
                scores.pop()
            elif operand == "D":
                scores.append(2 * scores[-1])
            else:
                scores.append(int(operand))
        return sum(scores)