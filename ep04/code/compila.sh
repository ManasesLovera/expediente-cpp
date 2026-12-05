#!/usr/bin/env bash
# Compila cada ejemplo con su estándar (-Wall -Wextra -pedantic) y guarda compilación y ejecución en salidas/NN.log
# Baja prioridad para no cargar la CPU.
cd "$(dirname "$0")"; mkdir -p salidas bin
CXX=${CXX:-g++}
std_de() { case "$1" in 01_*|06a_*|09a_*) echo c++14;; *) echo c++17;; esac; }
corre() { # archivo estándar log [flags extra]
  local f=$1 std=$2 log=$3 b; b=$(basename "${1%.cpp}"); local extra=${4:-}
  { echo "\$ $CXX -std=$std -Wall -Wextra -pedantic $extra $f -o $b" | tr -s ' '
    nice -n 19 $CXX -std=$std -Wall -Wextra -pedantic $extra "$f" -o "bin/$b" 2>&1; rc=$?
    echo "[compilación: código $rc]"
    if [ $rc -eq 0 ]; then echo "\$ ./$b"; (cd bin && ./"$b" 2>&1); echo "[ejecución: código $?]"; fi
  } > "$log"
}
rm -rf bin/report
for f in [0-9]*.cpp; do
  b=${f%.cpp}; x=""
  [ "$b" = 16_dangling ] && x="-g -fsanitize=address"
  corre "$f" "$(std_de "$f")" "salidas/$b.log" "$x"
done
# "Antes" de C++17: lo nuevo no compila como C++14 y lo eliminado sí se aceptaba
corre 02_after.cpp c++14 salidas/02_after_cxx14.log
corre 11_elision.cpp c++14 salidas/11_elision_cxx14.log
corre 19_bool_inc.cpp c++14 salidas/19_bool_inc_cxx14.log
corre 20_register.cpp c++14 salidas/20_register_cxx14.log
# Variable en un header incluido por dos archivos .cpp: sin inline (old) y con inline (new)
for v in old new; do
  { echo "\$ $CXX -std=c++17 -Wall -Wextra -pedantic -I$v main.cpp users.cpp -o users"
    (cd 08_inline && nice -n 19 $CXX -std=c++17 -Wall -Wextra -pedantic -I$v main.cpp users.cpp -o ../bin/users_$v 2>&1); rc=$?
    echo "[compilación: código $rc]"
    if [ $rc -eq 0 ]; then echo "\$ ./users"; ./bin/users_$v 2>&1; echo "[ejecución: código $?]"; fi
  } > salidas/08_inline_$v.log
done
