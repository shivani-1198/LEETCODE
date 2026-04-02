def lengthOfLongestSubstring(s):
    char_set = {}
    longest = 0
    left = 0
    right = 0
    n = len(s)
    while right < n:
        if s[right] in char_set:
            left = max(left, char_set[s[right]]+1)
        longest = max(longest, (right-left+1))
        char_set[s[right]] = right
        right += 1
    return(longest)


# Total TC -> O(N)
# SC -> O(N)

