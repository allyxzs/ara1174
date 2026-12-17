<p align="center"><img src="assets/demo.gif" alt="ARA 1174 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1174 logo" width="120"></p>

# ARA 1174 — Plan de Accesibilidad Física

**Planes graduales, bloque a bloque: pequeños pasos semanales desde donde estás hasta donde quieres llegar.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1174/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1174 crea planes graduales semana a semana desde tu nivel inicial hasta el objetivo, con tope conservador de crecimiento de 12%/semana, descanso incluido e hitos cada cuatro semanas — y dice con honestidad cuando el objetivo necesita más semanas.

- Panel amarillo mostaza de bloques, % del objetivo como número grande
- Tope seguro de crecimiento: añade semanas en vez de forzar el ritmo
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código
- Interfaz trilingüe: inglés (predeterminado), portugués y español, con selector EN/PT/ES visible y preferencia guardada en localStorage.

## Interfaz

![ARA 1174](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo

Python, standard library only — zero dependencies.

```bash
./bin/ara1174 demo
./bin/ara1174 plan exemplo/plano.json
./bin/ara1174 grafico assets/grafico.svg
./bin/ara1174 serve   # http://127.0.0.1:11740
make check
```

## Demo determinista

```text
ARA 1174 — Physical Accessibility Plan (demo, 2026-12-17)
Your gradual plan — Walk to the park gate: 100%
  Week 1: 11.2 minutes × 3
  Week 2: 12.5 minutes × 3
  Week 3: 13.9 minutes × 3
  Week 4: 15.5 minutes × 3 · milestone — celebrate and rest an extra day
  Week 5: 17.3 minutes × 3
  Week 6: 19.3 minutes × 3
  Week 7: 21.6 minutes × 3
  Week 8: 24.1 minutes × 3 · milestone — celebrate and rest an extra day
  Week 9: 26.9 minutes × 3
  Week 10: 30.0 minutes × 3 · milestone — celebrate and rest an extra day
  The target is reachable within the safe 12%/week cap.
  Rest days are built in: never train the same effort two days in a row.
```

## Entrada de ejemplo

Mira [`exemplo/`](exemplo/) — datos ficticios fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1174","porta":11740}` |
| GET | `/api/demo?lang=en|pt|es` | deterministic demo summary |
| POST | `/api/plan?lang=en|pt|es` | main analysis (JSON body; see exemplo/) |

## Pruebas

```bash
make check  # pruebas (incl. paridad EN/PT/ES) + diff del gráfico + demo + ejemplo
```

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:11740`, sin red externa, sin CDN, sin telemetría, solo biblioteca estándar. Tus datos nunca salen de tu máquina.

## Límites honestos

Ayuda de planificación con tope conservador de crecimiento. No es fisioterapia ni consejo médico; adáptalo con un profesional cualificado, sobre todo tras lesión o cirugía. Para y busca atención si algo duele.

## Licencia

MIT © 2026 allyxzs
