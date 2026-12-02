class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t): return ''
        target = Counter(t)
        formed = 0
        res = ''
        l = 0
        window = {}
        required = len(target)
        min_len = float('inf')
        for r in range(len(s)):
            char = s[r]
            window[char] = window.get(char, 0) + 1

            if char in target and window[char] == target[char]:
                formed += 1
            
            while formed == required:
                if r-l+1 < min_len:
                    min_len = r-l+1
                    res = s[l:r+1]
                left_char = s[l]
                window[left_char] -= 1

                if left_char in target and window[left_char] < target[left_char]:
                    formed -= 1
                l += 1
        return res


