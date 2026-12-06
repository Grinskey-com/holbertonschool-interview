#!/usr/bin/python3
"""Prime Game module."""


def isWinner(x, nums):
    """Determine the overall winner across x rounds of Prime Game."""
    if not nums or x <= 0:
        return None

    rounds = min(x, len(nums))
    max_n = max(nums[:rounds])

    if max_n < 2:
        return "Ben" if rounds > 0 else None

    is_prime = [True] * (max_n + 1)
    is_prime[0] = False
    is_prime[1] = False

    p = 2
    while p * p <= max_n:
        if is_prime[p]:
            for multiple in range(p * p, max_n + 1, p):
                is_prime[multiple] = False
        p += 1

    # Prefix sum of prime counts up to index i
    prime_counts = [0] * (max_n + 1)
    count = 0
    for i in range(max_n + 1):
        if is_prime[i]:
            count += 1
        prime_counts[i] = count

    maria_wins = 0
    ben_wins = 0

    for i in range(rounds):
        n = nums[i]
        if n < 0:
            n = 0
        if prime_counts[n] % 2 == 1:
            maria_wins += 1
        else:
            ben_wins += 1

    if maria_wins > ben_wins:
        return "Maria"
    if ben_wins > maria_wins:
        return "Ben"
    return None
