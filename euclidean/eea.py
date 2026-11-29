def euclides(a, b):
    a, b = abs(a), abs(b)

    while b:
        r = a % b
        a, b = b, r

    return a


def eea(a, b):
    rem = [a, b]
    quot = []

    s = [1, 0]
    t = [0, 1]

    i = 2
    while rem[-1]:
        next_q, next_r = divmod(rem[i - 2], rem[i - 1])
        quot.append(next_q)
        rem.append(next_r)
        next_s = s[i - 2] - next_q * s[i - 1]
        next_t = t[i - 2] - next_q * t[i - 1]
        s.append(next_s)
        t.append(next_t)

        i += 1

    return i-2, rem, s, t, quot


def inverse(a, n):
    t, newt = 0, 1
    r, newr = n, a

    while newr != 0:
        quotient = r // newr

        t, newt = newt, t - quotient * newt
        r, newr = newr, r - quotient * newr

    if r > 1:
        raise Exception(f"{a} is not invertible mod {n}")
    if t < 0:
        t = t + n

    return t


if __name__ == '__main__':
    a, b = 126, 35

    ell, rem, s, t, quot = eea(a, b)

    print(ell, rem, s, t, quot, sep='\n')
    print(ell, rem[ell], s[ell], t[ell], quot[ell-1])

    S = s[ell]
    T = t[ell]
    GCD = rem[ell]

    print(f"{a}*{S} + {b}*{T} = {a*S} + {b*T} = {a*S + b*T} = {GCD}")
    #print(euclides(a, b))

