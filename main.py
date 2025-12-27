import heapq
from typing import List, Tuple

def min_cost_to_connect_cables(cables: List[int]) -> Tuple[int, List[Tuple[int, int, int]]]:
    if not cables:
        return 0, []
    if len(cables) == 1:
        return 0, []

    heap = cables[:]
    heapq.heapify(heap)

    total_cost = 0
    steps = []

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        s = a + b

        total_cost += s
        steps.append((a, b, s))

        heapq.heappush(heap, s)

    return total_cost, steps

if __name__ == "__main__":
    cables = [8, 4, 6, 12]

    cost, steps = min_cost_to_connect_cables(cables)

    print("Порядок з'єднання:")
    for a, b, s in steps:
        print(f"  {a} + {b} = {s}")

    print("Мінімальні загальні витрати:", cost)
