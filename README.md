# Urban Trees & Green Curator · ARA 6060

![demo](assets/demo.gif)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

[![CI](https://github.com/allyxzs/ara6060/actions/workflows/ci.yml/badge.svg)](https://github.com/allyxzs/ara6060/actions/workflows/ci.yml)

<img src="assets/logo.svg" width="84" align="right" alt="Urban Trees & Green Curator logo">

**Collection of seeds and seedlings for the sidewalk.** Crystal, local-first, trilingual (EN/PT/ES).

## What it does

Collection of seeds and seedlings for the sidewalk. The demo is offline and deterministic: same input, same output, every time.

- Label every packet with species, street and date: unlabeled seeds are just tiny mysteries by next spring.
- Plant only where the sidewalk and the city allow, with room for roots and wires: a seedling is a thirty-year decision.
- Progress is information, not pressure: a slower city week is data for the plan, and real life sets the pace before any deadline. For health or emergency decisions, seek a qualified professional or emergency services.
- Everything stays on this device: export a local JSON backup you control; nothing about your neighbors, your home or you is sent anywhere.

![Screenshot](assets/print.png)

## Run it

You need [Crystal](https://crystal-lang.org/install/) 1.10+ (no shards, stdlib only).

```sh
make demo     # deterministic demo
make serve    # web UI + API
make check    # format, specs, demo, chart diff, build
```

Then open <http://127.0.0.1:60600> — EN by default, PT/ES in the selector (preference saved).

## Real example (deterministic demo)

Inputs (see `exemplo/entrada.json`):

- **Seed packets to collect** = `80.0`
- **Already collected** = `20.0`
- **Packets per week** = `5.0`
- **Weeks of collecting** = `8.0`

Outputs:

- **Packets still to collect**: `60.0`
- **Needed per week**: `7.5`
- **Projected collected**: `60.0`
- **Collection progress (%)**: `25.0`

```console
$ ./bin/ara6060 demo
Urban Trees & Green Curator
{"agent": "ara6060", "name": "Urban Trees & Green Curator", "inputs": [80.0, 20.0, 5.0, 8.0], "result": [60.0, 7.5, 60.0, 25.0]}
$ ./bin/ara6060 calculate 80.0 20.0 5.0 8.0 1
```

![Headline figure by pace](assets/grafico.svg)

## API

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI |
| `GET /api/health` | `{"ok":true,"agent":"ara6060","port":60600}` |
| `GET /api/demo` | Deterministic demo as JSON |
| `POST /api/calculate` | `{"a":..,"b":..,"c":..,"d":..,"variant":1}` → result JSON |

## Architecture

Single Crystal program: pure calculation core, CLI, and a stdlib `HTTP::Server` bound to `127.0.0.1` only. The trilingual page (EN default, PT, ES, preference saved in `localStorage`) is embedded in the binary; the same formula runs in the browser, the CLI and `POST /api/calculate`, and specs pin all three to the same numbers.

## Privacy

Local-first and private: no account, no cloud, no telemetry, no external requests. Your neighbors, home and notes never leave this machine; export and import are local JSON files you control.

## Honest limits

Educational, local-first tool: no accounts, no tracking, nothing leaves this device; no data about neighbors or your home is sent anywhere. It does not replace a qualified professional or emergency services and gives no personalized health or safety recommendation. Health and emergencies are educational only: in an emergency, call the emergency services. Collection days, eco-points and tree work follow your city services: check official schedules before acting. Label every packet with species, street and date: unlabeled seeds are just tiny mysteries by next spring.

## Tests

`make check` runs `crystal tool format --check`, `crystal spec` (core math with a hand-checked case, pace factor, validation, educational limits in the three languages, local export/import, trilingual page, accessibility example - skip link, visible focus, aria-live, reduced motion, alt text - linked READMEs, deterministic chart), the demo, a chart diff and a clean build.

## License

MIT © 2026 allyxzs. Part of the ARA family (60xx · Neighborhood, City & Urban Life).
