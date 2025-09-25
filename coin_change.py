from typing import Dict, List, Tuple

DENOMS: List[int] = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount: int, denoms: List[int] = None) -> Dict[int, int]:
    """
    Жадібний алгоритм розміну.
    Повертає словник {номінал: кількість}.
    Складність: O(k), де k — кількість номіналів.
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if denoms is None:
        denoms = DENOMS

    result: Dict[int, int] = {}
    for coin in sorted(denoms, reverse=True):
        if amount == 0:
            break
        cnt, amount = divmod(amount, coin)
        if cnt:
            result[coin] = cnt
    return result

def find_min_coins(amount: int, denoms: List[int] = None) -> Dict[int, int]:
    """
    Динамічне програмування (мінімальна кількість монет).
    Повертає словник {номінал: кількість}.
    Складність: O(k * S), де k — кількість номіналів, S — сума.
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if amount == 0:
        return {}
    if denoms is None:
        denoms = DENOMS
    denoms = sorted(denoms)  # для стабільної реконструкції

    INF = 10**9
    dp = [0] + [INF] * amount       # dp[s] — мінімальна кількість монет для суми s
    prev = [-1] * (amount + 1)      # prev[s] — остання монета для суми s

    for s in range(1, amount + 1):
        for coin in denoms:
            if coin <= s and dp[s - coin] + 1 < dp[s]:
                dp[s] = dp[s - coin] + 1
                prev[s] = coin

    if dp[amount] >= INF:
        raise ValueError("Неможливо розміняти задану суму цими номіналами")

    # Реконструкція відповіді
    res: Dict[int, int] = {}
    s = amount
    while s > 0:
        coin = prev[s]
        res[coin] = res.get(coin, 0) + 1
        s -= coin

    return dict(sorted(res.items()))  # у зростанні номіналів для читабельності

def find_min_coins_with_order(amount: int, denoms: List[int] = None) -> Tuple[int, List[int]]:
    """
    Те саме ДП, але повертає також список використаних монет (у порядку рек.)
    Перший елемент кортежу — мінімальна кількість монет.
    """
    if denoms is None:
        denoms = DENOMS
    res = find_min_coins(amount, denoms)
    coins_list: List[int] = []
    for c, cnt in res.items():
        coins_list.extend([c] * cnt)
    coins_list.sort()
    return sum(res.values()), coins_list

if __name__ == "__main__":
    amt = 113
    print("Greedy:", find_coins_greedy(amt))      # {50: 2, 10: 1, 2: 1, 1: 1}
    print("DP    :", find_min_coins(amt))         # {1: 1, 2: 1, 10: 1, 50: 2}
    print("DP (k, list):", find_min_coins_with_order(amt))
