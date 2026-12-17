<p align="center"><img src="assets/demo.gif" alt="ARA 1174 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1174 logo" width="120"></p>

# ARA 1174 — Plano de Acessibilidade Física

**Planos graduais, bloco a bloco: pequenos passos semanais de onde você está até onde quer chegar.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1174/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1174 monta planos graduais semana a semana do seu nível inicial até o alvo, com teto conservador de crescimento de 12%/semana, descanso embutido e marcos a cada quatro semanas — e diz com honestidade quando o alvo precisa de mais semanas.

- Dashboard amarelo-mostarda de blocos, % do alvo como número grande
- Teto seguro de crescimento: adicione semanas em vez de forçar o ritmo
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código
- Interface trilíngue: inglês (padrão), português e espanhol, com seletor EN/PT/ES visível e preferência salva em localStorage.

## Interface

![ARA 1174](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Python, standard library only — zero dependencies.

```bash
./bin/ara1174 demo
./bin/ara1174 plan exemplo/plano.json
./bin/ara1174 grafico assets/grafico.svg
./bin/ara1174 serve   # http://127.0.0.1:11740
make check
```

## Demo determinística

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

## Entrada de exemplo

Veja [`exemplo/`](exemplo/) — dados fictícios fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1174","porta":11740}` |
| GET | `/api/demo?lang=en|pt|es` | deterministic demo summary |
| POST | `/api/plan?lang=en|pt|es` | main analysis (JSON body; see exemplo/) |

## Testes

```bash
make check  # testes (incl. paridade EN/PT/ES) + diff do gráfico + demo + exemplo
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:11740`, sem rede externa, sem CDN, sem telemetria, só biblioteca padrão. Seus dados nunca saem da sua máquina.

## Limites honestos

Ajuda de planejamento com teto conservador de crescimento. Não é fisioterapia nem orientação médica; adapte com profissional qualificado, sobretudo após lesão ou cirurgia. Pare e procure atendimento se algo doer.

## Licença

MIT © 2026 allyxzs
