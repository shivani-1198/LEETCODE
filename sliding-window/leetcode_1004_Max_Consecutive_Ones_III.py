def longestOnes(nums, k):
    longest = 0
    left = 0
    num_zeros = 0
    window_size = 0
    for right in range(len(nums)):
        window_size += 1

        if nums[right] == 0:
            num_zeros += 1

        if num_zeros > k:
            window_size -= 1
            if nums[left] == 0:
                num_zeros -= 1
            left += 1
        
        if num_zeros <= k:
            longest = max(longest, window_size)

    return longest

