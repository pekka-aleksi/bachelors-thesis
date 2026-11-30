#include "library.h"

#include <iostream>

unsigned long long my_exp(unsigned long long generator, unsigned long long exponent, unsigned long long modulo) {

    std::bitset<64> bin(exponent);

    //std::cout << bin << " c++ " << generator << " " << exponent << " " << modulo;

    generator %= modulo;

    unsigned long long result = 1;

    for (int i = 63; i >= 0; i--) {

        result = (result * result) % modulo;

        if (bin[i])
            result = (result * generator) % modulo;

    }
    //std::cout << " " << result << std::endl;

    //std::cout << "Generator " << generator << "\tExponent " << exponent << std::endl;
    return result;
}
