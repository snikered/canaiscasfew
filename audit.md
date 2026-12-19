# Auditoria de Qualidade do EPG

- **Gerado em (BRT):** 19/12/2026 09:21:01 -0300
- **Arquivo analisado:** `output/epg.xml.gz`
- **Canais no XML:** **741** | **Programas:** **57827**
- **Canais SEM programa agora:** **3**
- **Canais com buracos (>2m):** **34** / 741
- **Canais com grade curta (<24h):** **2**
- **Canais vazios (0 programas):** **0** | **IDs inseguros:** **0**
- **Canais do catálogo sem EPG (missing):** **1093** (BR reais: **43** | PPV/Eventos: 304 | Estrangeiros: 679 | Duplicatas/lixo: 67)

## ⚠️ Fontes com erro nesta execução

- **Open-EPG BR 4:** `Falha ao baixar (HTTP Error 404: Not Found)`

## 🔴 Canais SEM programa no horário atual (3)

| Canal (ID) | Fonte | Futuras | Próximo Programa | Motivo Provável |
|---|---|---:|---|---|
| `globo.mirante.sao.luis` | Globo Oficial API | 72.1h | 20/12 04:30 (Corujão I - Quincas Berro D') | Falta de conteúdo na fonte única (Globo Oficial API) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.tv.tambau` | Open-EPG BR | 20.6h | 19/12 23:15 (Aeroporto - Área Restrita) | Divergência/match entre fontes (1/18 concordam, conf. 18%) — tapa-buracos bloqueou fontes divergentes |
| `sbt.tv.tambau.pb` | Open-EPG BR | 20.6h | 19/12 23:15 (Aeroporto - Área Restrita) | Divergência/match entre fontes (1/18 concordam, conf. 18%) — tapa-buracos bloqueou fontes divergentes |

## 🟡 Canais com buracos na programação (>2m) — Top 34 de 34

| Canal (ID) | Fonte | Buracos | Maior | Exemplos | Motivo Provável |
|---|---|---:|---:|---|---|
| `dpa.fast` | Open-EPG BR | 138 | 19m | 19/12 03:24-03:30 (5m), 19/12 04:50-05:10 (19m) | Falta de conteúdo em todas as fontes (3 fontes com buraco na origem) |
| `band.belem` | MiTV | 3 | 120m | 21/12 11:30-13:30 (120m), 21/12 19:30-21:30 (120m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `band.pa` | MiTV | 3 | 120m | 21/12 11:30-13:30 (120m), 21/12 19:30-21:30 (120m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `eptv.araraquara` | Globo Oficial API | 1 | 1440m | 21/12 04:00-04:00 (1440m) | Falta de conteúdo na fonte única (Globo Oficial API) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `globo.mirante.sao.luis` | Globo Oficial API | 1 | 1420m | 19/12 04:50-04:30 (1420m) | Falta de conteúdo na fonte única (Globo Oficial API) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `conmebol.tv.4` | Claro TV+ API | 1 | 180m | 21/12 00:00-03:00 (180m) | Lacuna comum nas fontes alinhadas (base: Claro TV+ API, 3 fontes, conf. 51%) |
| `eptv.campinas` | Globo Oficial API | 1 | 170m | 22/12 01:10-04:00 (170m) | Divergência/match entre fontes (2/4 concordam, conf. 46%) — tapa-buracos bloqueou fontes divergentes |
| `eptv.central.sao.carlos` | Globo Oficial API | 1 | 170m | 22/12 01:10-04:00 (170m) | Divergência/match entre fontes (2/4 concordam, conf. 46%) — tapa-buracos bloqueou fontes divergentes |
| `eptv.sao.carlos` | Globo Oficial API | 1 | 170m | 22/12 01:10-04:00 (170m) | Divergência/match entre fontes (2/4 concordam, conf. 46%) — tapa-buracos bloqueou fontes divergentes |
| `globo.epcampinas` | Globo Oficial API | 1 | 170m | 22/12 01:10-04:00 (170m) | Divergência/match entre fontes (2/4 concordam, conf. 46%) — tapa-buracos bloqueou fontes divergentes |
| `globo.epsao.carlos` | Globo Oficial API | 1 | 170m | 22/12 01:10-04:00 (170m) | Divergência/match entre fontes (2/4 concordam, conf. 46%) — tapa-buracos bloqueou fontes divergentes |
| `globo.eptv.central` | Globo Oficial API | 1 | 170m | 22/12 01:10-04:00 (170m) | Divergência/match entre fontes (2/4 concordam, conf. 46%) — tapa-buracos bloqueou fontes divergentes |
| `globo.eptv.central.sao.carlos.sp` | Globo Oficial API | 1 | 170m | 22/12 01:10-04:00 (170m) | Divergência/match entre fontes (2/4 concordam, conf. 46%) — tapa-buracos bloqueou fontes divergentes |
| `rede.amazonica.cruzeiro.do.sul` | Globo Oficial API | 1 | 90m | 22/12 04:00-05:30 (90m) | Falta de conteúdo na origem regional (Globo Oficial API; 3 fontes) — afiliada/grade local veio com lacuna |
| `Pantanal` | Dearbulut BR | 1 | 75m | 20/12 01:45-03:00 (75m) | Falta de conteúdo em todas as fontes (2 fontes com buraco na origem) |
| `sbt.ma` | Dearbulut BR | 1 | 75m | 20/12 01:45-03:00 (75m) | Divergência/match entre fontes (1/15 concordam, conf. 33%) — tapa-buracos bloqueou fontes divergentes |
| `sbt.sao.luiz.ma` | Dearbulut BR | 1 | 75m | 20/12 01:45-03:00 (75m) | Divergência/match entre fontes (1/15 concordam, conf. 33%) — tapa-buracos bloqueou fontes divergentes |
| `sony.movies` | EPGShare BR1 | 1 | 70m | 22/12 04:50-06:00 (70m) | Lacuna comum nas fontes alinhadas (base: EPGShare BR1, 8 fontes, conf. 68%) |
| `RMINAS` | MiTV | 1 | 60m | 21/12 05:00-06:00 (60m) | Lacuna comum nas fontes alinhadas (base: MiTV, 3 fontes, conf. 53%) |
| `rede.familia` | MiTV | 1 | 60m | 21/12 04:00-05:00 (60m) | Lacuna comum nas fontes alinhadas (base: MiTV, 3 fontes, conf. 57%) |
| `sbt.alagoas` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.alagoas.tv.ponta.verde` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.ba` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.jornal` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.jornal.pe` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.maringa` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.mg` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.pe` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.pi` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.sc` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.to` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.tv.jornal.recife` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `sbt.tv.piaui` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |
| `tv.cidade.verde.picos` | MiTV | 1 | 45m | 20/12 17:15-18:00 (45m) | Falta de conteúdo na origem regional (MiTV; 2 fontes) — afiliada/grade local veio com lacuna |

## 🟠 Canais com grade curta (<24h futuras) (2)

| Canal (ID) | Fonte | Futuras | Progs | Motivo Provável |
|---|---|---:|---:|---|
| `sbt.tv.tambau` | Open-EPG BR | 20.6h | 4 | Divergência/match entre fontes (1/18 concordam, conf. 18%) — tapa-buracos bloqueou fontes divergentes |
| `sbt.tv.tambau.pb` | Open-EPG BR | 20.6h | 4 | Divergência/match entre fontes (1/18 concordam, conf. 18%) — tapa-buracos bloqueou fontes divergentes |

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
