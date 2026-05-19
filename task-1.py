from typing import List, Dict

coins = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(coins: List[int], amount: int) -> Dict[int, int]:
    coins.sort(reverse=True)

    current_amount = amount
    result = {}

    for coin in coins:
        if current_amount >= coin:
            number = current_amount // coin
            result[coin] = number
            current_amount -= number * coin

    return result

def find_min_coins(coins: List[int], amount: int) -> Dict[int, int]:
    min_count = [0] + [float('inf')] * amount
    last_coin = [0] * (amount + 1)

    for s in range(1, amount + 1):
        for coin in coins:
            if coin <= s and min_count[s - coin] + 1 < min_count[s]:
                min_count[s] = min_count[s - coin] + 1
                last_coin[s] = coin

    result: Dict[int, int] = {}
    current_amount = amount
    while current_amount > 0:
        coin = last_coin[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin

    return result


if __name__ == '__main__':
    amount = 113

    print(f"Greedy algorythm (for amount {amount}): {find_coins_greedy(coins, amount)}")
    print(f"Dynamic programming (for amount {amount}): {find_min_coins(coins, amount)}")