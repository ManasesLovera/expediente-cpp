#!/usr/bin/env bash
# Compila cada ejemplo con su estándar (-Wall -Wextra -pedantic) y guarda compilación y ejecución en salidas/NN.log
# Baja prioridad para no cargar la CPU.
cd "$(dirname "$0")"; mkdir -p salidas bin
CXX=${CXX:-g++}
std_de() { case "$1" in 01_*|07a_*) echo c++03;; 20_*) echo c++14;; *) echo c++11;; esac; }
corre() { # archivo estándar log [-pthread]
  local f=$1 std=$2 log=$3 b=${1%.cpp} extra=${4:-}
  { echo "\$ $CXX -std=$std -Wall -Wextra -pedantic $extra $f -o $b" | tr -s ' '
    nice -n 19 $CXX -std=$std -Wall -Wextra -pedantic $extra "$f" -o "bin/$b" 2>&1; rc=$?
    echo "[compilación: código $rc]"
    if [ $rc -eq 0 ]; then echo "\$ ./$b"; (cd bin && ./"$b" 2>&1); echo "[ejecución: código $?]"; fi
  } > "$log"
}
for f in [0-9]*.cpp; do
  b=${f%.cpp}; x=""; [ "$b" = 18_hilos ] || [ "$b" = 19_sin_join ] && x=-pthread
  corre "$f" "$(std_de "$f")" "salidas/$b.log" "$x"
done
# El "después" no compila como C++03; lo de C++14 no compila como C++11
corre 02_despues.cpp c++03 salidas/02_despues_cxx03.log
corre 20_cpp14.cpp c++11 salidas/20_cpp14_cxx11.log
