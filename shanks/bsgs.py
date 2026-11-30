import math
import time
import ctypes

from euclidean.eea import inverse
from fastbin.exp import fast_power as pypower

cpp_dll = '../cpp/cmake-build-debug/cpp.dll'
lib = ctypes.windll.LoadLibrary(name=cpp_dll)
fast_power = lib.my_exp


def bsgs(Y, g, N):

    start_time = time.time()

    sqrt_N = int(math.floor(math.sqrt(N - 1)))
    d = {fast_power(g, i, N): i for i in range(1, sqrt_N + 1)}
    #d2 = {pypower(g, i, N): i for i in range(1, sqrt_N + 1)}
    #for a, a2 in zip(d, d2):
    #    assert a == a2

    g_inverse = inverse(g, N)
    u = fast_power(g_inverse, sqrt_N, N)
    #u2 = pypower(g_inverse, sqrt_N, N)
    #assert u == u2

    h = Y
    for j in range(1, sqrt_N + 1):
        G = fast_power(u, j, N)
        #G2 = pypower(u, j, N)

        #assert G == G2, f"{G} != {G2} {type(G)} {type(G2)}"
        y_trial = (h * G) % N
        #y_trial2 = (h * G2) % N
        #assert y_trial == y_trial2, f"{y_trial} != {y_trial2} {type(y_trial)} {type(y_trial2)}"
        if y_trial in d:
            print(f"\tBSGS ({N} modulo) done: {time.time() - start_time} seconds")
            return j * sqrt_N + d[y_trial]

    print("WE FAILED")

if __name__ == '__main__':
    #result1 = bsgs(Y=20, g=5, N=53)
    #print("->", result1, "->", 5**result1 % 53)
    #result2 = bsgs(Y=2, g=6, N=41)
    #print("->", result2, "->", 6**result2 % 41)
    # print(5**11 % 53)

    PRIMES = [331_777, 16_785_407, 54_018_521, 214_748_357, 342_999_977, 788_748_341, 988_748_323, 2_147_483_647,
          4_347_483_557, 6_547_483_043, 8_547_483_037, 16_148_168_401]

    GENERATORS = [5, 5, 6, 2, 3, 2, 3, 7, 5, 2, 2, 22]

    for generator, prime in zip(GENERATORS, PRIMES):
        print(f"Calculating for prime {prime}")
        print("result :", bsgs(Y=2021, g=generator, N=prime))


