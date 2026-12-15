def sum_even(nums):
    """Return the sum of the even numbers in a list of integers."""
    return sum(n for n in nums if n % 2 == 0)


if __name__ == "__main__":
    sample = [3, 1, 4, 1, 5, 9, 2, 6]
    print(sum_even(sample))  # 12