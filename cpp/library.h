#pragma once

#define MATHLIBRARY_EXPORTS

#ifdef MATHLIBRARY_EXPORTS
#define MATHLIBRARY_API __declspec(dllexport)
#else
#define MATHLIBRARY_API __declspec(dllimport)
#endif


#include <bitset>

extern "C" MATHLIBRARY_API unsigned long long  my_exp(unsigned long long, unsigned long long, unsigned long long);
