#include "library.h"

#include <iostream>

unsigned long long my_exp(unsigned long long generator, unsigned long long exponent, unsigned long long modulo) {
    std::bitset<64> bin(exponent);

    unsigned long long b = generator;

    unsigned long long result = 1;
    unsigned long long prev_result = 1;

    for (int i = 63; i >= 0; i--) {

        //std::cout << i << "\t" << bin[i] << std::endl;

        if (bin[i] == 1) {
            //std::cout << "1: Result " << result << std::endl;
            result = prev_result * prev_result * b % modulo;
            prev_result = result;
        }
        else {
            //std::cout << "0: Result " << result << std::endl;
            result = prev_result * prev_result % modulo;
            prev_result = result;
        }
    }

    //std::cout << "Generator " << generator << "\tExponent " << exponent << std::endl;
    return result;
}
