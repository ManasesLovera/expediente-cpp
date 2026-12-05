# FUENTES — Expediente C++ #01
Consultadas el 2026-12-05. Solo se incluyen en el guion datos confirmados en estas páginas.

| ID | Fuente | URL |
|----|--------|-----|
| F1 | Bjarne Stroustrup — Biografía oficial | https://www.stroustrup.com/bio.html |
| F2 | Bjarne Stroustrup — FAQ | https://www.stroustrup.com/bs_faq.html |
| F3 | B. Stroustrup, "A History of C++: 1979–1991" (HOPL-II) | https://www.stroustrup.com/hopl2.pdf |
| F4 | isocpp.org — FAQ "Big Picture" | https://isocpp.org/wiki/faq/big-picture |
| F5 | Bjarne Stroustrup — "C++ Applications" (últ. modif. 13-may-2021; el autor no garantiza su exactitud) | https://www.stroustrup.com/applications.html |
| F6 | D. M. Ritchie, "The Development of the C Language" (Bell Labs) | https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html |
| F7 | Bjarne Stroustrup — FAQ (secciones sobre estándar, compatibilidad con C y diseño) | https://www.stroustrup.com/bs_faq.html |

## Afirmación → fuente
| Escena | Afirmación | Fuente |
|---|---|---|
| 2 | Ken Thompson creó B (1969–70); Dennis Ritchie convirtió B en C (1971–73) en Bell Labs | F6 |
| 2 | Núcleo de UNIX reescrito en C en el verano de 1973 | F6 |
| 2 | C++ tomó de Simula clases, clases derivadas y funciones virtuales | F2 |
| 3 | Nacido en Aarhus, Dinamarca, 1950; Cand.Scient. Aarhus 1975; Ph.D. Cambridge 1979 | F1 |
| 3 | Simulador distribuido en Simula; >80 % del tiempo en el recolector de basura; reescritura en BCPL "horrible" | F3 §2.1 |
| 3 | 1979: se une al Computer Science Research Center de Bell Labs, Nueva Jersey | F1 |
| 4 | Problema: distribuir el kernel de UNIX en red y modularizarlo (Murray Hill) | F3 §2.2 |
| 4 | Requisitos: clases tipo Simula, tipado estático, velocidad tipo BCPL, enlace simple, portabilidad | F3 §2.1 |
| 5 | Abril 1979 inicio de C with Classes; octubre 1979 preprocesador Cpre | F3 §2.2 |
| 5 | Cita: "I wanted to write efficient systems programs in the styles encouraged by Simula67." | F2 |
| 5 | Nombre C84 descartado; "C++" propuesto por Rick Mascitti, verano 1983 | F2, F3 §3 |
| 5 | Cfront escrito en C++; arrancado con traductor "C with Classes"→C escrito en C | F2 |
| 5 | Uso interno en AT&T agosto 1983; primera implementación comercial octubre 1985 | F2, F4 |
| 5 | Libro "The C++ Programming Language" impreso en octubre 1985 | F3 §1 |
| 6 | C elegido por flexibilidad, eficiencia, disponibilidad y portabilidad | F3 §2.4.4 |
| 6 | Compatibilidad con C: "a key language design decision rather than a marketing gimmick" | F7 |
| 6 | "a facility must not just be useful, it must be affordable" | F7 |
| 7 | Adobe, Chromium, Firefox, MySQL, rover de JPL en Marte | F5 |
| 7 | Usuarios "in the millions"; comité de ~200 personas | F4 |
| 8 | Primer estándar ISO ratificado en 1998 (C++98) | F7 |

## Descartado o pendiente
- Créditos de Simula a Dahl y Nygaard: no verificados aún en fuente primaria → no se mencionan.
- Fechas de Cfront: HOPL-II indica construcción entre primavera de 1982 y verano de 1983; el propio documento muestra una pequeña inconsistencia entre fechas del libro y Release 1.0 → el guion solo usa "octubre de 1985" (F2/F4).
- Lista de aplicaciones (F5): última actualización 2021 y sin garantía del autor → se presenta explícitamente como "su lista".

## Verificaciones de producción (2026-12-05)

- Snippets recompilados con **gcc/g++ 15.2.0** (Ubuntu 15.2.0-16ubuntu1), `-Wall -Wextra -pedantic`: `pila.c`, `pila.cpp` e `incremento.c` imprimen `42` sin avisos.
  `pila_error.cpp` produce exactamente el error mostrado en pantalla: `‘int Pila::tope’ is private within this context` (salida completa en `snippets/pila_error.log`).
- El código que aparece en pantalla se comparó carácter a carácter con los archivos compilados (idéntico).
- Citas: en pantalla se muestra la traducción al español junto al original en inglés y la atribución "Bjarne Stroustrup, FAQ · stroustrup.com" (F2/F7). "horrible" se atribuye a HOPL-II (F3).
- Escena 7: la foto del rover Curiosity se rotula como **imagen ilustrativa**; F5 no especifica qué rover.
- Escena 5: el rótulo usa "Oct. 1985: versión comercial" (F2/F4) en lugar de "Cfront 1.0", que no se verificó como nombre de esa versión.
