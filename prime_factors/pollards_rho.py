import collections
import math


def g(x, modulo):
    return (x ** 2 + 1) % modulo


def find(n, trial_x=2):
    x = trial_x  # starting value
    y = x
    d = 1

    step = 0
    while d == 1:
        x = g(x, n)
        y = g(g(y, n), n)

        #print("STEP", step, "X", x, "Y", y)

        d = math.gcd(abs(x - y), n)

        step += 1

    if d == n:
        raise Exception("Did not find")
    else:
        return d


def get_factors(N):

    i = 2

    found_factors = collections.Counter()
    trial_x = 2
    retry = 0

    while i*i <= N and retry < 10:

        try:
            factor = find(n=N, trial_x=trial_x+retry)

            while N % factor == 0:
                N //= factor
                found_factors[factor] += 1

        except Exception:
            retry += 1

        #print(N)

    # * retries for pollard's rho failure

    return found_factors



if __name__ == '__main__':

    find(8051)
    print(get_factors(8051))
    print("-"*80)
    #print(get_factors(10403))
