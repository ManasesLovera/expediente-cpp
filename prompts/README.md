# Prompts de los episodios

Un prompt por episodio de "Expediente C++ | Curso en español: de 1979 a C++ moderno".

## Uso

- Una sesión nueva de Claude Code por episodio, en la carpeta del proyecto.
- Empieza el episodio 2 cuando el 1 esté aprobado y exista la skill
  `expediente-cpp`.
- Los prompts 2 a 8 piden el episodio de punta a punta, sin checkpoints de
  aprobación: la sesión termina entregando el MP4 final.
- Pega un solo prompt cada vez.

## Archivos

| Archivo | Episodio | Duración |
| --- | --- | --- |
| `ep01_origen.md` | 1. "El problema que lo creó" | 5-7 min |
| `ep02_fundamentos_cpp98.md` | 2. "Las piezas del lenguaje" | 10-12 min |
| `ep03_cpp11_cpp14.md` | 3. "El renacimiento: nace el C++ moderno" | 10-12 min |
| `ep04_cpp17.md` | 4. "C++17: menos ceremonia" | 7-9 min |
| `ep05_cpp20.md` | 5. "C++20: el gran salto" | 10-12 min |
| `ep06_cpp23_cpp26.md` | 6. "El expediente sigue abierto" | 8-10 min |
| `ep07_terminal_a_tu_app.md` | 7. "Armando el caso: de la terminal a tu app" | 12-15 min |
| `ep08_frameworks_librerias.md` | 8. "Los aliados" | 8-10 min |

## Notas

- `ep01_origen.md` es una copia de `../PROMPT_CLAUDE_CODE.md` (el original se
  dejó en su sitio), con líneas en blanco añadidas para markdownlint y sin la
  sección "ESTADO ACTUAL" de la sesión del episodio 1, para poder empezar de
  cero.
- Las palabras de guion de los episodios 3 a 8 se estimaron a ~150 palabras por
  minuto, igual que el episodio 2 (1500-1800 para 10-12 min).
