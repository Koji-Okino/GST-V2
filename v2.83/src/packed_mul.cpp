// Optional GMP accelerator for the nonnegative-integer product in a Newton shift.
// Input is two byte lengths on one line, then the two unsigned little-endian buffers.
#include <gmpxx.h>
#include <iostream>
#include <vector>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif
int main() {
#ifdef _WIN32
    _setmode(_fileno(stdin), _O_BINARY);
    _setmode(_fileno(stdout), _O_BINARY);
#endif
    std::size_t n,m;
    if (!(std::cin>>n>>m) || std::cin.get()!='\n') return 1;
    std::vector<unsigned char> a(n), b(m), out(n+m);
    std::cin.read(reinterpret_cast<char*>(a.data()),n);
    std::cin.read(reinterpret_cast<char*>(b.data()),m);
    if (!std::cin) return 2;
    mpz_class x,y;
    mpz_import(x.get_mpz_t(),n,-1,1,0,0,a.data());
    mpz_import(y.get_mpz_t(),m,-1,1,0,0,b.data());
    x*=y;
    std::size_t count;
    mpz_export(out.data(),&count,-1,1,0,0,x.get_mpz_t());
    std::cout.write(reinterpret_cast<char*>(out.data()),count);
    return !std::cout;
}
