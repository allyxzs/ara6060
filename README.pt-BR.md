# Curador de Árvores e Verde Urbano · ARA 6060

![demo](assets/demo.gif)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

[![CI](https://github.com/allyxzs/ara6060/actions/workflows/ci.yml/badge.svg)](https://github.com/allyxzs/ara6060/actions/workflows/ci.yml)

<img src="assets/logo.svg" width="84" align="right" alt="Curador de Árvores e Verde Urbano logo">

**Coleção de sementes e mudas para a calçada.** Crystal, local-first, trilingual (EN/PT/ES).

## O que faz

Coleção de sementes e mudas para a calçada. A demo é offline e determinística: mesma entrada, mesma saída, sempre.

- Etiquete cada pacote com espécie, rua e data: semente sem etiqueta vira só um mistério miúdo na primavera seguinte.
- Plante só onde a calçada e a cidade permitem, com espaço para raízes e fios: uma muda é uma decisão de trinta anos.
- Progresso é informação, não pressão: uma semana de cidade mais lenta é dado para o plano, e a vida real dita o ritmo antes de qualquer prazo. Para decisões de saúde ou emergência, procure profissional habilitado ou serviços de emergência.
- Tudo fica neste aparelho: exporte um backup JSON local sob seu controle; nada sobre seus vizinhos, sua casa ou você é enviado a lugar nenhum.

![Captura de tela](assets/print.png)

## Como rodar

Você precisa de [Crystal](https://crystal-lang.org/install/) 1.10+ (sem shards, só stdlib).

```sh
make demo     # deterministic demo
make serve    # web UI + API
make check    # format, specs, demo, chart diff, build
```

Depois abra <http://127.0.0.1:60600> — EN por padrão, PT/ES no seletor (preferência salva).

## Exemplo real (demo determinística)

Entradas (veja `exemplo/entrada.json`):

- **Pacotes de sementes a coletar** = `80.0`
- **Já coletados** = `20.0`
- **Pacotes por semana** = `5.0`
- **Semanas de coleta** = `8.0`

Saídas:

- **Pacotes que faltam coletar**: `60.0`
- **Necessário por semana**: `7.5`
- **Projeção de coletados**: `60.0`
- **Progresso da coleção (%)**: `25.0`

```console
$ ./bin/ara6060 demo
Urban Trees & Green Curator
{"agent": "ara6060", "name": "Urban Trees & Green Curator", "inputs": [80.0, 20.0, 5.0, 8.0], "result": [60.0, 7.5, 60.0, 25.0]}
$ ./bin/ara6060 calculate 80.0 20.0 5.0 8.0 1
```

![Figura principal por ritmo](assets/grafico.svg)

## API

| Rota | Descrição |
|---|---|
| `GET /` | Interface web trilíngue |
| `GET /api/health` | `{"ok":true,"agent":"ara6060","port":60600}` |
| `GET /api/demo` | Demo determinística em JSON |
| `POST /api/calculate` | `{"a":..,"b":..,"c":..,"d":..,"variant":1}` → result JSON |

## Arquitetura

Programa Crystal único: núcleo de cálculo puro, CLI e `HTTP::Server` da stdlib ligado só em `127.0.0.1`. A página trilíngue (EN padrão, PT, ES, preferência salva em `localStorage`) vai embutida no binário; a mesma fórmula roda no navegador, na CLI e no `POST /api/calculate`, e os specs prendem os três aos mesmos números.

## Privacidade

Local e privado: sem conta, sem nuvem, sem telemetria, sem requisições externas. Seus vizinhos, sua casa e suas notas nunca saem desta máquina; exportar e importar são arquivos JSON locais sob seu controle.

## Limites honestos

Ferramenta educativa e local: sem contas, sem rastreamento, nada sai deste aparelho e nenhum dado de vizinhos ou da sua casa é enviado a lugar nenhum. Não substitui profissional habilitado nem serviços de emergência e não dá recomendação personalizada de saúde ou segurança. Saúde e emergência são só educativos: em emergência, ligue para os serviços de emergência. Dias de coleta, ecopontos e manejo de árvores seguem os serviços da sua cidade: confira os horários oficiais antes de agir. Etiquete cada pacote com espécie, rua e data: semente sem etiqueta vira só um mistério miúdo na primavera seguinte.

## Testes

`make check` roda `crystal tool format --check`, `crystal spec` (matemática do núcleo com caso conferido à mão, fator de ritmo, validação, limites educativos nos três idiomas, exportar/importar local, página trilíngue, exemplo de acessibilidade - link de pulo, foco visível, aria-live, movimento reduzido, texto alternativo - READMEs linkados, gráfico determinístico), a demo, um diff do gráfico e um build limpo.

## License

MIT © 2026 allyxzs. Parte da família ARA (60xx · Bairro, Cidade & Vida Urbana).
