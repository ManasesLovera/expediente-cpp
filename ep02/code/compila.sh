#!/usr/bin/env bash
# Compila cada ejemplo con -std=c++98 -Wall -Wextra -pedantic y guarda la salida en salidas/NN.log
cd "$(dirname "$0")"; mkdir -p salidas bin
CXX=${CXX:-g++}
for f in [0-9]*.cpp; do
  b=${f%.cpp}; log=salidas/$b.log
  { echo "\$ $CXX -std=c++98 -Wall -Wextra -pedantic $f -o $b"
    $CXX -std=c++98 -Wall -Wextra -pedantic "$f" -o "bin/$b" 2>&1; rc=$?
    echo "[compilación: código $rc]"
    if [ $rc -eq 0 ]; then echo "\$ ./$b"; (cd bin && ./"$b" 2>&1); echo "[ejecución: código $?]"; fi
  } > "$log"
done
# La fuga: AddressSanitizer / LeakSanitizer
{ echo "\$ $CXX -std=c++98 -Wall -Wextra -pedantic -g -fsanitize=address 01_fuga.cpp -o 01_fuga"
  $CXX -std=c++98 -Wall -Wextra -pedantic -g -fsanitize=address 01_fuga.cpp -o bin/01_fuga_asan 2>&1; echo "[compilación: código $?]"
  echo "\$ ./01_fuga"; ./bin/01_fuga_asan 2>&1; echo "[ejecución: código $?]"; } > salidas/01_fuga_asan.log
# El >> de C++98 compila en C++11
{ echo "\$ $CXX -std=c++11 -Wall -Wextra -pedantic 16_mayor_mayor.cpp"; $CXX -std=c++11 -Wall -Wextra -pedantic 16_mayor_mayor.cpp -o bin/16_cxx11 2>&1; echo "[compilación: código $?]"; } > salidas/16_mayor_mayor_cxx11.log
rm -f bin/informe.txt
