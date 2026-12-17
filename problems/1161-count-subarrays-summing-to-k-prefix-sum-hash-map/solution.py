def count_and_longest_subarrays(nums, k):
    count = 0
    longest = 0
    s = 0

    d = {0: [-1, 1]}  # prefix sum: [earliest index, frequency]

    for i, num in enumerate(nums):
        s += num

        if s - k in d:
            count += d[s - k][1]
            longest = max(longest, i - d[s - k][0])

        if s in d:
            d[s][1] += 1
        else:
            d[s] = [i, 1]

    return (count, longest)