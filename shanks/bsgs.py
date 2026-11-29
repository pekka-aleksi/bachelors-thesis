import math
import time

from euclidean.eea import inverse
from fastbin.exp import fast_power


def bsgs(Y, g, N):

    start_time = time.time()

    sqrt_N = int(math.floor(math.sqrt(N - 1)))
    d = {fast_power(x=g, n=i, MOD=N): i for i in range(sqrt_N + 1)}

    g_inverse = inverse(g, N)
    u = fast_power(g_inverse, sqrt_N, MOD=N)

    h = Y
    for j in range(1, sqrt_N + 1):
        y_trial = (h * fast_power(u, j, MOD=N)) % N
        if y_trial in d:
            print(f"\tBSGS ({N} modulo) done: {time.time() - start_time} seconds")
            return j * sqrt_N + d[y_trial]


if __name__ == '__main__':
    result1 = bsgs(Y=20, g=5, N=53)
    print("->", result1, "->", 5**result1 % 53)
    result2 = bsgs(Y=2, g=6, N=41)
    print("->", result2, "->", 6**result2 % 41)
    # print(5**11 % 53)


    PRIMES = [331_777, 16_785_407, 54_018_521, 214_748_357, 342_999_977, 788_748_341, 988_748_323, 2_147_483_647,
          4_347_483_557, 6_547_483_043, 8_547_483_037, 16_148_168_401]

    GENERATORS = [5, 5, 6, 2, 3, 2, 3, 7, 5, 2, 2, 22]

    for generator, prime in zip(GENERATORS, PRIMES):
        print(bsgs(g=generator, Y=2021, N=prime))


