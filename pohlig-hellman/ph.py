from fastbin.exp import fast_power
from prime_factors.pollards_rho import get_factors

from generator_finder.trial import find_generator_ZnZstar
from shanks.bsgs import bsgs
from sympy.ntheory.modular import crt
from sympy import factorint
import time

def ph(generator, target, modulo):

    start_time = time.time()

    groupsize = modulo - 1
    qe_dict = factorint(groupsize)
    print(groupsize, qe_dict)
    g = {q: pow(generator, groupsize // pow(q, e), modulo) for q, e in qe_dict.items()}
    h = {q: pow(target, groupsize // pow(q, e), modulo) for q, e in qe_dict.items()}

    congruences = {}
    for (Q, E), lhs, rhs in zip(qe_dict.items(), g.values(), h.values()):
        print(f"Calling BSGS for subgroup {Q} ** {E}, problem {lhs%modulo} = {rhs%modulo} mod {modulo}")
        result = bsgs(g=lhs, Y=rhs, N=modulo)
        congruences[Q ** E] = result

    moduli = congruences.keys()
    residues = congruences.values()
    print(moduli, residues)
    results = crt(moduli, residues)

    for result in results:
        print(result, ":", generator ** result % modulo, "=", target % modulo)

    print(f"Total time for Pohlig-Hellman: {time.time() - start_time} seconds")

    return congruences


if __name__ == '__main__':
    """
    print(ph(generator=find_generator_ZnZstar(11_251), target=9689, modulo=11_251))
    print("-"*80)
    print(ph(generator=find_generator_ZnZstar(100_057), target=9689, modulo=100_057))
    print("-" * 80)
    print(ph(generator=find_generator_ZnZstar(1_000_081), target=9689, modulo=1_000_081))
    print("-" * 80)
    print(ph(generator=find_generator_ZnZstar(10_000_139), target=10000137, modulo=10_000_139))
    print("-" * 80)
    """
    size = 11_251**3
    g = find_generator_ZnZstar(size)
    print(size, g)
    print(ph(generator=g, target=100, modulo=size))
