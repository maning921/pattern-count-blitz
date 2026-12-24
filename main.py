"""Pattern Count Blitz: exact overlapping occurrence counts.

Reads one case from /input/<id>.in (or $MAKEFUN_INPUT_DIR) and writes one
count per line, in pattern order, to /output/<id>.out (or
$MAKEFUN_OUTPUT_DIR).  Python 3.13, standard library only, single file.

Counting strategy, per distinct pattern (repeats answered separately):
  * length 1, or a pattern that cannot overlap itself (its smallest period
    equals its length): bytes.count is exact, and it runs in C.
  * short self-overlapping patterns (<= 64 letters): big-integer
    bit-parallel matching.  One bit per text position per letter, built
    with bytes.translate + int.from_bytes (both C); the pattern is then
    matched by shifting and ANDing, and the set bits are the occurrences.
  * long self-overlapping patterns: bytes.find plus run counting.  When a
    match is followed by another one period later, the whole periodic run
    is measured at once (longest common prefix against the pattern's
    periodic extension, found by binary search with C-level slice
    compares) and every match inside it is counted in one step.
"""

import ast
import os

SHORT_LIMIT = 64


def smallest_period(pat):
    """Smallest period of pat via its prefix function (KMP borders)."""
    m = len(pat)
    pi = [0] * m
    k = 0
    for i in range(1, m):
        while k and pat[i] != pat[k]:
            k = pi[k - 1]
        if pat[i] == pat[k]:
            k += 1
        pi[i] = k
    return m - pi[m - 1]


class BitMasks:
    """Lazily built per-letter bit masks over the text.

    Bit i of mask[c] is 1 exactly when text[i] == c, packed one bit per
    text position.  Built in C: the text is split into its 8 interleaved
    subsequences, each translated to 0/1 bytes and read as an integer
    (whose set bits sit 8 apart), then the 8 pieces are shifted by 0..7
    and ORed together so the bits land on consecutive positions.
    """

    def __init__(self, text):
        self.text = text
        self.cache = {}

    def mask(self, letter):
        got = self.cache.get(letter)
        if got is None:
            table = bytes(1 if i == letter else 0 for i in range(256))
            text = self.text
            got = 0
            for k in range(8):
                got |= int.from_bytes(text[k::8].translate(table), "little") << k
            self.cache[letter] = got
        return got

    def count(self, pat):
        """Bit-parallel count of pat in the text."""
        acc = self.mask(pat[0])
        for j in range(1, len(pat)):
            acc &= self.mask(pat[j]) >> j
            if not acc:
                return 0
        return acc.bit_count()


def count_long(text, pat, period):
    """Count a long self-overlapping pattern via find + run counting."""
    n = len(text)
    m = len(pat)
    total = 0
    start = 0
    while True:
        s = text.find(pat, start)
        if s < 0:
            return total
        if s + period + m <= n and text[s + period:s + period + m] == pat:
            # Inside a periodic run: measure how far the text keeps the
            # pattern's period, then count every match in the run at once.
            rem = n - s
            ext = (pat[:period] * (rem // period + 1))[:rem]
            lo = m + period
            hi = rem
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if text[s:s + mid] == ext[:mid]:
                    lo = mid
                else:
                    hi = mid - 1
            total += (lo - m) // period + 1
            start = s + lo - m + 1
        else:
            total += 1
            start = s + 1


def solve(text, patterns):
    masks = BitMasks(text)
    n = len(text)
    answers = {}
    out = []
    for pat in patterns:
        got = answers.get(pat)
        if got is None:
            m = len(pat)
            if m > n:
                got = 0
            elif m == 1:
                got = text.count(pat)
            else:
                period = smallest_period(pat)
                if period == m:
                    got = text.count(pat)
                elif m <= SHORT_LIMIT:
                    got = masks.count(pat)
                else:
                    got = count_long(text, pat, period)
            answers[pat] = got
        out.append(str(got))
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    names.sort()
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as f:
        line1 = f.readline()
        line2 = f.readline()
    text = line1[8:-2]
    patterns = ast.literal_eval(line2[11:].decode("ascii"))
    counts = solve(text, [p.encode("ascii") for p in patterns])
    stem = names[0][:-3]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(counts))
        f.write("\n")


if __name__ == "__main__":
    main()
