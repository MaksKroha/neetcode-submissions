class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        arr = [False] * (len(s) + 1)
        arr[0] = True

        for i in range(1, len(s) + 1):
            for w_i, word in enumerate(wordDict):
                if len(word) > i:
                    continue
                
                prefix_idx = i - len(word)
                arr[i] = arr[i] or (arr[prefix_idx] and s[prefix_idx: i] == word)
        return arr[-1]
            