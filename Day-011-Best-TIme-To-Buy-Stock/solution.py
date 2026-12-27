def max_profit_slow(prices: list[int]) -> int:
    best = 0

    for buy in range(len(prices)):
        for sell in range(buy + 1, len(prices)):
            profit = prices[sell] - prices[buy]
            if profit > best:
                best = profit

    return best


def max_profit(prices: list[int]) -> int:
    min_price = float("inf")
    best = 0

    for price in prices:
        if price < min_price:
            min_price = price

        profit = price - min_price

        if profit > best:
            best = profit

    return best


tests = [
    [7, 1, 5, 3, 6, 4],
    [7, 6, 4, 3, 1],
    [5],
    [2, 4, 1],
    [3, 3, 3],
    [1, 2, 3, 4, 5],
    [],
]

for prices in tests:
    print(max_profit(prices))

    import time

prices = list(range(10_000, 0, -1))

start = time.time()
max_profit_slow(prices)
print("slow:", time.time() - start)

start = time.time()
max_profit(prices)
print("fast:", time.time() - start)