"""固定分母、每件一票、门槛含等号。用逐个补齐的穷举核对上下界。"""
from fractions import Fraction
from itertools import product


def decision(total, yes, unknown, threshold):
    if not (total > 0 and 0 <= yes <= yes + unknown <= total
            and 0 <= threshold <= 1):
        raise ValueError("先核分母、状态及门槛")
    lo, hi = Fraction(yes, total), Fraction(yes + unknown, total)
    return ("达标" if lo >= threshold else "未达" if hi < threshold else "待核",
            lo if lo == hi else None)


if __name__ == "__main__":
    count = 0
    for n in range(1, 11):
        for yes in range(n + 1):
            for u in range(n - yes + 1):
                possible = {Fraction(yes + sum(bits), n)
                            for bits in product((0, 1), repeat=u)}
                for threshold in [Fraction(i, 20) for i in range(21)]:
                    votes = {v >= threshold for v in possible}
                    label = {frozenset([True]): "达标", frozenset([False]): "未达",
                             frozenset([True, False]): "待核"}[frozenset(votes)]
                    assert decision(n, yes, u, threshold) == (
                        label, next(iter(possible)) if len(possible) == 1 else None)
                    count += 1
    print(count, "组边界推演通过")
