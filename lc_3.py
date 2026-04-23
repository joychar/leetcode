class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #双指针滑动窗口
        left = 0
        right = 0
        length = 0
        max_length = 0
        window = set()
        for right in range(len(s)):
            if s[right] not in window:
                window.add(s[right])
                length += 1
                if length > max_length:
                    max_length = length
            else:
                while(s[right] in window):
                    window.remove(s[left])
                    left += 1
                    length -= 1
                window.add(s[right])
                length += 1
        return max_length