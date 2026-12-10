class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0": 
            return 0
        elif len(s) == 1:
            return 1

        arr = [1, (1 if 10 <= int(s[:2]) <= 26 else 0) + (1 if s[1] != "0" else 0)]

        for i in range(2, len(s)):
            # print(f"10 <= {s[i-1:i+1]} <= 26    {10 <= int(s[i-1:i+1]) <= 26}")
            arr.append(
                (arr[i-2] if 10 <= int(s[i-1:i+1]) <= 26 else 0)
                + (arr[i-1] if s[i] != "0" else 0)
            )
        print(arr)
        return arr[-1]