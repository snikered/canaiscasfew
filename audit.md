# Auditoria de Qualidade do EPG

- **Gerado em (BRT):** 26/12/2026 10:15:57 -0300
- **Arquivo analisado:** `output/epg.xml.gz`
- **Canais no XML:** **742** | **Programas:** **57327**
- **Canais SEM programa agora:** **0**
- **Canais com buracos (>2m):** **9** / 742
- **Canais com grade curta (<24h):** **0**
- **Canais vazios (0 programas):** **0** | **IDs inseguros:** **0**
- **Canais do catálogo sem EPG (missing):** **1094** (BR reais: **42** | PPV/Eventos: 306 | Estrangeiros: 679 | Duplicatas/lixo: 67)

## ⚠️ Fontes com erro nesta execução

- **Open-EPG BR 4:** `Falha ao baixar (HTTP Error 404: Not Found)`

## 🟡 Canais com buracos na programação (>2m) — Top 9 de 9

| Canal (ID) | Fonte | Buracos | Maior | Exemplos | Motivo Provável |
|---|---|---:|---:|---|---|
| `dpa.fast` | Globoplay Oficial API | 152 | 45m | 26/12 04:24-04:30 (5m), 26/12 04:54-05:40 (45m) | Falta de conteúdo em todas as fontes (3 fontes com buraco na origem) |
| `box.kids.tv` | Vivo Play API | 3 | 7m | 29/12 01:15-01:22 (7m), 29/12 05:15-05:22 (7m) | Lacuna comum nas fontes alinhadas (base: Vivo Play API, 8 fontes, conf. 67%) |
| `sbt.sp` | IPTV-EPG BR | 1 | 240m | 29/12 02:00-06:00 (240m) | Lacuna comum nas fontes alinhadas (base: IPTV-EPG BR, 6 fontes, conf. 54%) |
| `sbt.ba` | MiTV | 1 | 90m | 27/12 17:15-18:45 (90m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.maringa` | MiTV | 1 | 90m | 27/12 17:15-18:45 (90m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.mg` | MiTV | 1 | 90m | 27/12 17:15-18:45 (90m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `sbt.pe` | MiTV | 1 | 90m | 27/12 17:15-18:45 (90m) | Falta de conteúdo na fonte única (MiTV) — nenhuma outra fonte cobriu o canal para tapar o buraco |
| `rede.familia` | MiTV | 1 | 60m | 28/12 04:00-05:00 (60m) | Lacuna comum nas fontes alinhadas (base: MiTV, 5 fontes, conf. 51%) |
| `recordtv.sp` | IPTV-EPG BR | 1 | 10m | 28/12 02:30-02:40 (10m) | Lacuna comum nas fontes alinhadas (base: IPTV-EPG BR, 2 fontes, conf. 55%) |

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
| TBC BRASIL CENTRAL GO | `auto.tbcbrasilcentralgo` | Falta de conteúdo ou fonte fora do ar (Open-EPG BR 4) |

*... e mais 2 canais BR em `audit.json`.*
