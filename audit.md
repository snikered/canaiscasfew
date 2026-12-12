# Auditoria de Qualidade do EPG

- **Gerado em (BRT):** 12/12/2026 04:12:38 -0300
- **Arquivo analisado:** `output/epg.xml.gz`
- **Canais no XML:** **741** | **Programas:** **60480**
- **Canais SEM programa agora:** **1**
- **Canais com buracos (>2m):** **35** / 741
- **Canais com grade curta (<24h):** **1**
- **Canais vazios (0 programas):** **0** | **IDs inseguros:** **0**
- **Canais do catálogo sem EPG (missing):** **1093** (BR reais: **43** | PPV/Eventos: 304 | Estrangeiros: 679 | Duplicatas/lixo: 67)

## ⚠️ Fontes com erro nesta execução

- **Open-EPG BR 4:** `Falha ao baixar (HTTP Error 404: Not Found)`

## 🔴 Canais SEM programa no horário atual (1)

| Canal (ID) | Fonte | Futuras | Próximo Programa | Motivo Provável |
|---|---|---:|---|---|
| `sbt.cuiaba.mt` | Dearbulut BR | 23.3h | 12/12 06:00 (SBT Notícias) | Divergência/match entre fontes (1/3 concordam, conf. 22%) — tapa-buracos bloqueou fontes divergentes |

## 🟡 Canais com buracos na programação (>2m) — Top 35 de 35

| Canal (ID) | Fonte | Buracos | Maior | Exemplos | Motivo Provável |
|---|---|---:|---:|---|---|
| `dpa.fast` | Open-EPG BR | 116 | 34m | 11/12 22:24-22:30 (5m), 11/12 22:54-23:00 (5m) | Falta de conteúdo em todas as fontes (3 fontes com buraco na origem) |
| `idealtv.br` | MiTV | 4 | 120m | 13/12 20:00-22:00 (120m), 14/12 04:00-06:00 (120m) | Divergência/match entre fontes (2/4 concordam, conf. 42%) — tapa-buracos bloqueou fontes divergentes |
| `band.belem` | MiTV | 3 | 120m | 14/12 11:30-13:30 (120m), 14/12 19:30-21:30 (120m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `band.pa` | MiTV | 3 | 120m | 14/12 11:30-13:30 (120m), 14/12 19:30-21:30 (120m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `ESCOLA` | EPGShare BR2 | 1 | 489m | 13/12 17:15-01:24 (489m) | Divergência/match entre fontes (3/8 concordam, conf. 42%) — tapa-buracos bloqueou fontes divergentes |
| `sbt.cuiaba.mt` | Dearbulut BR | 1 | 195m | 12/12 02:45-06:00 (195m) | Divergência/match entre fontes (1/3 concordam, conf. 22%) — tapa-buracos bloqueou fontes divergentes |
| `FilmAndArts.br` | Claro TV+ API | 1 | 140m | 14/12 07:25-09:45 (140m) | Lacuna comum nas fontes alinhadas (base: Claro TV+ API, 14 fontes, conf. 78%) |
| `Pantanal` | Dearbulut BR | 1 | 75m | 12/12 01:45-03:00 (75m) | Falta de conteúdo em todas as fontes (2 fontes com buraco na origem) |
| `sbt.ma` | Dearbulut BR | 1 | 75m | 12/12 01:45-03:00 (75m) | Divergência/match entre fontes (2/16 concordam, conf. 34%) — tapa-buracos bloqueou fontes divergentes |
| `sbt.sao.luiz.ma` | Dearbulut BR | 1 | 75m | 12/12 01:45-03:00 (75m) | Divergência/match entre fontes (2/16 concordam, conf. 34%) — tapa-buracos bloqueou fontes divergentes |
| `RMINAS` | MiTV | 1 | 60m | 14/12 05:00-06:00 (60m) | Divergência/match entre fontes (1/3 concordam, conf. 34%) — tapa-buracos bloqueou fontes divergentes |
| `rede.familia` | MiTV | 1 | 60m | 14/12 04:00-05:00 (60m) | Divergência/match entre fontes (1/3 concordam, conf. 34%) — tapa-buracos bloqueou fontes divergentes |
| `sbt.alagoas` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.alagoas.tv.ponta.verde` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.ba` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.cuiaba` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 3 fontes) — afiliada/grade local veio com lacuna |
| `sbt.jangadeiro` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 3 fontes) — afiliada/grade local veio com lacuna |
| `sbt.jangadeiro.ce` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 3 fontes) — afiliada/grade local veio com lacuna |
| `sbt.jornal` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.jornal.pe` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.maringa` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.mg` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.mt` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 3 fontes) — afiliada/grade local veio com lacuna |
| `sbt.pa` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 3 fontes) — afiliada/grade local veio com lacuna |
| `sbt.pa.guajara` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 3 fontes) — afiliada/grade local veio com lacuna |
| `sbt.para` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 3 fontes) — afiliada/grade local veio com lacuna |
| `sbt.pe` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.pi` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.sc` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.to` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.tv.aratu.bahia` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 3 fontes) — afiliada/grade local veio com lacuna |
| `sbt.tv.jornal.recife` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.tv.piaui` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.tv.serra.dourada` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 3 fontes) — afiliada/grade local veio com lacuna |
| `tv.cidade.verde.picos` | MiTV | 1 | 45m | 13/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |

## 🟠 Canais com grade curta (<24h futuras) (1)

| Canal (ID) | Fonte | Futuras | Progs | Motivo Provável |
|---|---|---:|---:|---|
| `sbt.cuiaba.mt` | Dearbulut BR | 23.3h | 20 | Divergência/match entre fontes (1/3 concordam, conf. 22%) — tapa-buracos bloqueou fontes divergentes |

## ⚪ Canais BR sem EPG (missing no catálogo) (43)

| Canal | Target ID | Motivo Provável |
|---|---|---|
| SBT PLUS Novelas | `auto.sbtplusnovelas` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| Love Nature | `auto.lovenature` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| TV GIDEOES | `auto.tvgideoes` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| BLACK IS KING | `auto.blackisking` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| Casqueiro TV | `auto.casqueirotv` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| CHDTV | `auto.chdtv` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| COM BRASIL | `auto.combrasil` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| GOSPEL MOVIES TELEVISION | `auto.gospelmoviestelevision` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| IGREJA UNIVERSAL | `auto.igrejauniversal` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| LIVEHENRIQUEANDJULIANO1904 | `auto.livehenriqueandjuliano1904` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| MusicTop | `auto.musictop` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| NATURE TIME | `auto.naturetime` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| NEW BRASIL | `auto.newbrasil` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| Play TV Horse | `auto.playtvhorse` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| Rede Universo TV | `auto.redeuniversotv` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| SBT PLUS Silvio Santos | `auto.sbtplussilviosantos` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| SBT PLUS Tvzyn | `auto.sbtplustvzyn` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| SPORTSNET | `auto.sportsnet` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| TV Igreja Mundial | `auto.tvigrejamundial` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| TV Nova Juarez | `auto.tvnovajuarez` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| TV WS BRASIL | `auto.tvwsbrasil` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| Universo TV | `auto.universotv` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| AGROBRASILTV | `auto.agrobrasiltv` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| BAH! TV | `auto.bahtv` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| CATVE | `auto.catve` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| CENTRALTOP TV | `auto.centraltoptv` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| DJTV | `auto.djtv` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| FRFRANCE243 | `auto.frfrance243` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| Igreja Mundial | `auto.igrejamundial` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| IGREJA MUNDIAL IMPD | `auto.igrejamundialimpd` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| KIDS MAIS | `auto.kidsmais` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| MUsic MC Dance | `auto.musicmcdance` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| REDE GENIISES | `auto.redegeniises` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| Remo TV 1 | `auto.remotv1` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| RETRO MUSIC | `auto.retromusic` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| ROCK BR TV | `auto.rockbrtv` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| ROCK TV | `auto.rocktv` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| RS21 | `auto.rs21` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| SANTUÁRIO DE FÁTIMA | `auto.santuariodefatima` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |
| SPORTV 4 | `auto.sportv4` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |

*... e mais 3 canais BR em `audit.json`.*
