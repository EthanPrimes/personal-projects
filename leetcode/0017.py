# Attempt 1: very fast, successful

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        num_to_let = {
            2: ["a", "b", "c"],
            3: ["d", "e", "f"],
            4: ["g", "h", "i"],
            5: ["j", "k", "l"],
            6: ["m", "n", "o"],
            7: ["p", "q", "r", "s"],
            8: ["t", "u", "v"],
            9: ["w", "x", "y", "z"],
        }
        dig_set = set([""])
        for d in digits:
            new_set = set()
            for elt in dig_set:
                new_set.update(elt + let for let in num_to_let[int(d)])

            dig_set = new_set

        return list(dig_set)
