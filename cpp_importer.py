import ctypes


if __name__ == '__main__':

    name = './cpp/cmake-build-debug/cpp.dll'

    L = ctypes.windll

    lib = L.LoadLibrary(name=name)

    print(lib.my_exp(3, 3, 5))



