from typing import override


class coder:
    def __init__(self, n: int, k: int, syscode: int, poly: list[list[int]]) -> None:
        self.buff: int = 0
        self.out: int = 0
        self.loop: int = 0
        self.total_bits: int = 0

        self.n: int = n
        self.k: int = k
        self.syscode: int = syscode
        self.poly: list[list[int]] = poly

    @override
    def __str__(self) -> str:
        return f"coder(n={self.n}, k={self.k}, r={self.n-self.k})"

    def get_bit(self, buff: int, b: int) -> int:
        return buff >> b & 1

    def push(self, sym: int) -> None:
        self.buff <<= 1
        self.buff |= sym & 1
        self.loop += 1
        self.total_bits += 1

        out: list[int] = []
        for i in self.poly:
            a = 0
            for grade in i:
                a ^= self.get_bit(self.buff, grade)
            out.append(a)

        if self.syscode and self.loop <= self.k:
            self.out <<= 1
            self.out |= sym & 1
        else:
            for i in out:
                self.out <<= 1
                self.out |= i & 1

        if self.loop == self.n:
            self.loop = 0

    def zero_needed(self) -> bool:
        return self.loop >= self.k

    def print(self) -> None:
        print("".join([str(self.get_bit(self.buff, i)) for i in range(self.n)]))
        for poly in self.poly:
            anchors = 0
            for grade in poly:
                anchors |= 1 << grade
                # print("│" if grade in i else " ", end="")
            anchors = [str(self.get_bit(anchors, i)) for i in range(max(poly) + 1)]
            # print("".join(anchors).replace("1", "│").replace("0", " "))
            for j, k in enumerate(anchors):
                if j == 0:
                    print("├" if k == "1" else "┌", end="")
                elif j == max(poly):
                    print("┘")
                else:
                    print("┴" if k == "1" else "─", end="")

        print("".join([str(self.get_bit(self.out, i)) for i in range(self.total_bits)]))
        print()
