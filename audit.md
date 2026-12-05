# Auditoria de Qualidade do EPG

- **Gerado em (BRT):** 05/12/2026 12:49:24 -0300
- **Arquivo analisado:** `output/epg.xml.gz`
- **Canais no XML:** **742** | **Programas:** **57433**
- **Canais SEM programa agora:** **3**
- **Canais com buracos (>2m):** **23** / 742
- **Canais com grade curta (<24h):** **0**
- **Canais vazios (0 programas):** **0** | **IDs inseguros:** **0**
- **Canais do catálogo sem EPG (missing):** **1092** (BR reais: **42** | PPV/Eventos: 304 | Estrangeiros: 679 | Duplicatas/lixo: 67)

## ⚠️ Fontes com erro nesta execução

- **Open-EPG BR 4:** `Falha ao baixar (HTTP Error 404: Not Found)`

## 🔴 Canais SEM programa no horário atual (3)

| Canal (ID) | Fonte | Futuras | Próximo Programa | Motivo Provável |
|---|---|---:|---|---|
| `sbt.tv.tambau` | Open-EPG BR | 26.2h | 05/12 23:15 (Aeroporto - Área Restrita) | Divergência/match entre fontes (1/16 concordam, conf. 21%) — tapa-buracos bloqueou fontes divergentes |
| `sbt.tv.tambau.pb` | Open-EPG BR | 26.2h | 05/12 23:15 (Aeroporto - Área Restrita) | Divergência/match entre fontes (1/16 concordam, conf. 21%) — tapa-buracos bloqueou fontes divergentes |
| `sportv.4` | Globo | 29.2h | 06/12 09:30 (Fórmula 1: Gp De Abi Dhabi -) | Falta de conteúdo na fonte única (Globo) — nenhuma outra fonte cobriu o canal para tapar o buraco |

## 🟡 Canais com buracos na programação (>2m) — Top 23 de 23

| Canal (ID) | Fonte | Buracos | Maior | Exemplos | Motivo Provável |
|---|---|---:|---:|---|---|
| `dpa.fast` | Open-EPG BR | 57 | 46m | 06/12 14:54-15:00 (5m), 06/12 15:24-15:30 (5m) | Lacuna comum nas fontes alinhadas (base: Open-EPG BR, 3 fontes, conf. 42%) |
| `sportv.4` | Globo | 3 | 1290m | 05/12 08:59-10:05 (65m), 05/12 11:59-09:30 (1290m) | Falta de conteúdo na fonte única (Globo) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `band.belem` | MiTV | 3 | 120m | 07/12 11:30-13:30 (120m), 07/12 19:30-21:30 (120m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `band.pa` | MiTV | 3 | 120m | 07/12 11:30-13:30 (120m), 07/12 19:30-21:30 (120m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `redetvpampa.br` | MiTV | 1 | 120m | 06/12 17:00-19:00 (120m) | Falta de conteúdo em todas as fontes (2 fontes com buraco na origem) |
| `rede.amazonica.cruzeiro.do.sul` | Globo Oficial API | 1 | 90m | 08/12 04:00-05:30 (90m) | Falta de conteúdo na origem regional (Globo Oficial API; 3 fontes) — afiliada/grade local veio com lacuna |
| `sbt.ma` | Dearbulut BR | 1 | 75m | 06/12 01:45-03:00 (75m) | Divergência/match entre fontes (1/14 concordam, conf. 31%) — tapa-buracos bloqueou fontes divergentes |
| `sbt.sao.luiz.ma` | Dearbulut BR | 1 | 75m | 06/12 01:45-03:00 (75m) | Divergência/match entre fontes (1/14 concordam, conf. 31%) — tapa-buracos bloqueou fontes divergentes |
| `rede.familia` | MiTV | 1 | 60m | 07/12 04:00-05:00 (60m) | Lacuna comum nas fontes alinhadas (base: MiTV, 3 fontes, conf. 53%) |
| `sbt.alagoas` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.alagoas.tv.ponta.verde` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.ba` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.jornal` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.jornal.pe` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.maringa` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.mg` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.pe` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.pi` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.sc` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.to` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.tv.jornal.recife` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.tv.piaui` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `tv.cidade.verde.picos` | MiTV | 1 | 45m | 06/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |

## ⚪ Canais BR sem EPG (missing no catálogo) (42)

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
| TBC BRASIL CENTRAL GO | `auto.tbcbrasilcentralgo` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |

*... e mais 2 canais BR em `audit.json`.*
