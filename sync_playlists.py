#!/usr/bin/env python3
"""Sincronizador Ultra-Rápido de Canais Ao Vivo + Mapa JSON para Servidor Xtream Proxy
(e suporte automático a links diretos de arquivos .M3U hospedados):
- Se a URL tiver username= e password=, consulta a API leve de Canais ao Vivo (get_live_categories + get_live_streams).
- Se player_api.php não retornar JSON válido (bloqueio ou servidor só m3u_plus), cai automaticamente para download direto de M3U.
- Se a URL for um link direto de .M3U (sem username/password), baixa a lista, recalibra todos os tvg-id com o epg.xml.gz e preserva catchup/tv_archive.
- Gera 'xtream_map_X.json', 'canais_X.m3u' e 'lista_X.m3u' e publica no Gist Secreto.
- Blindado para Smart TVs (Samsung Tizen / LG webOS): bloqueia '&', '!' ou '+' em tvg-id.
- Alinhado 100% com o merge_epg.py: respeita travas de país (PT/US/ARG/CO/MX), UFs estaduais e numeração de canais.
"""
from __future__ import annotations

import gzip
from collections import Counter
import html
import json
import os
import random
import re
import shutil
import subprocess
import tempfile
import unicodedata
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

import requests
try:
    import cloudscraper
except ImportError:
    cloudscraper = None

from merge_epg import (
    extract_foreign_country_code,
    extract_significant_digits,
    has_conflicting_channel_number,
    has_conflicting_region,
    is_smart_tv_safe_id,
    name_key,
    normalizar_canal,
    strip_qualities_keep_case,
)

EPG_GZ_CANDIDATES = [Path("output/epg.xml.gz"), Path("epg.xml.gz")]
REMOVE_ADULT = os.environ.get("REMOVE_ADULT", "1").strip().lower() in {"1", "true", "yes"}

BR_RESIDENTIAL_IPS = [
    "177.37.142.88",
    "179.218.44.19",
    "187.19.204.112",
    "189.40.92.201",
    "200.155.80.45",
    "201.17.110.73",
]

IPTV_USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "TiviMate/4.7.0 (Android 12)",
    "IPTVSmartersPlayer",
    "VLC/3.0.20 LibVLC/3.0.20",
]

ADULT_FILTER_RE = re.compile(
    r"(\bADULTO[S]?\b|\bXXX\b|\bSEXO\b|\bPORN[OÔ]?\b|\b18\+\b|\+\s*18\b|\bONLYFANS\b|"
    r"\bSEXY\s*HOT\b|\bPLAYBOY\b|\bSEX\s*PRIV[EÉ]\b|\bVENUS\b|\bBRAZZERS\b)",
    re.IGNORECASE,
)

_RE_NO_EPG_CHANNEL = re.compile(
    r"(^24H|\b24\s*H(?:S|ORAS)?\b|\b24/7\b|JOGOS\s+DO\s+DIA|ATUALIZA[CÇ][AÃ]O\s+DE\s+CONTE[UÚ]DO|"
    r"GUIA\s+DE\s+CANAIS|^PROGRAMA\s*-\s*|^ESPECIAL\s*-\s*|^CINE\s+(?!CANAL|BRASIL)|^LIVE\s+)",
    re.IGNORECASE,
)

_RE_M3U_ATTR = re.compile(r'([a-zA-Z0-9_-]+)="([^"]*)"')
_RE_VOD_URL = re.compile(r"/(?:movie|series)/", re.IGNORECASE)

CHANNEL_SYNONYMS: dict[str, list[str]] = {
    "E": ["eentertainment.br", "e.br", "E Entertainment", "E! Entertainment", "E!"],
    "E!": ["eentertainment.br", "e.br", "E Entertainment", "E! Entertainment", "E!"],
    "A E": ["ae.br", "AE", "A E", "A&E"],
    "AE": ["ae.br", "AE", "A E", "A&E"],
    "BM C NEWS": ["bmcnews.br", "BMC NEWS", "BM C NEWS", "BM&C NEWS"],
    "BMC NEWS": ["bmcnews.br", "BMC NEWS", "BM C NEWS", "BM&C NEWS"],
    "BM C": ["bmcnews.br", "BMC NEWS", "BM&C NEWS"],
    "FILM ARTS": ["FilmAndArts.br", "FilmAndArts.mx", "FILM AND ARTS", "FILM&ARTS"],
    "FILM AND ARTS": ["FilmAndArts.br", "FilmAndArts.mx", "FILM AND ARTS", "FILM&ARTS"],
    "FAST FUNBOX": ["FastAndFunBox.br", "FAST AND FUNBOX", "FAST & FUNBOX"],
    "MUSIC BOX BRASIL": ["MusicBoxBrazil.br", "musicboxbrazil.br", "auto.musicboxbrazil", "Music Box Brazil"],
    "TRAVEL BOX BRAZIL": ["TravelBoxBrazil.br", "auto.travelbox", "Travel Box Brazil"],
    "DISCOVERY CHANNEL": ["Discovery.br", "discovery.br", "auto.discovery", "Discovery"],
    "DISCOVERY ID": ["InvestigacaoDiscovery.br", "investigacaodiscovery.br", "auto.investigacaodiscovery", "Investigação Discovery"],
    "TVE": ["tve.br", "tvescola.br", "TVE", "TVE RS"],
    "TVE RS": ["tve.br", "tvescola.br", "TVE RS", "TVE"],
    "TVE BAHIA": ["tvebahia.br", "TVE BAHIA", "TVE Bahia"],
    "CAZE TV": ["caze.tv", "CAZE TV", "CAZETV"],
    "CAZETV": ["caze.tv", "CAZE TV", "CAZETV"],
    "CAZE TV 1": ["caze.tv", "CAZE TV", "CAZETV"],
    "CAZE TV 2": ["caze.tv", "CAZE TV", "CAZETV"],
    "CAZE TV 3": ["caze.tv", "CAZE TV", "CAZETV"],
    "DISNEY 1": ["disney.plus.1", "disney.plus.1.br", "DISNEY PLUS 1", "DISNEY+ 1"],
    "DISNEY PLUS 1": ["disney.plus.1", "disney.plus.1.br", "DISNEY PLUS 1", "DISNEY+ 1"],
    "HBO 2": ["HBO2.br", "hbo2.br", "HBO 2", "HBO2"],
    "HBO": ["hbo.br", "HBO.br", "HBO"],
    "HBO PLUS": ["HBOPlusBrasil.br", "hbo.plus.br", "HBOPlus.br", "HBO Plus"],
    "HBO FAMILY": ["HBOFamily.br", "hbo.family.br", "HBO Family"],
    "HBO SIGNATURE": ["HBOSignature.br", "hbo.signature.br", "HBO Signature"],
    "HBO MUNDI": ["HBOMundi.br", "hbo.mundi.br", "HBO Mundi", "MAX"],
    "MAX": ["HBOMundi.br", "HBO Mundi"],
    "HBO POP": ["HBOPop.br", "hbo.pop.br", "HBO Pop"],
    "HBO XTREME": ["HBOXtreme.br", "hbo.xtreme.br", "HBO Xtreme"],
    "DISCOVERY H H": ["DiscoveryHomeHealth.br", "discovery.home.and.health.br", "Discovery Home and Health", "Discovery Home & Health"],
    "DISCOVERY HEH": ["DiscoveryHomeHealth.br", "discovery.home.and.health.br", "Discovery Home and Health", "Discovery Home & Health"],
    "DISCOVERY HOME HEALTH": ["DiscoveryHomeHealth.br", "discovery.home.and.health.br", "Discovery Home and Health", "Discovery Home & Health"],
    "HOME HEALTH": ["DiscoveryHomeHealth.br", "discovery.home.and.health.br", "Discovery Home and Health", "Discovery Home & Health"],
    "UNIVERSAL STUDIO": ["Studiouniversal.br", "studiouniversal.br", "Studio Universal", "Universal Studio"],
    "STUDIO UNIVERSAL": ["Studiouniversal.br", "studiouniversal.br", "Studio Universal"],
    "UNIVERSAL CHANNEL": ["universal.br", "Universal.br", "Universal TV", "Universal Channel"],
    "UNIVERSAL TV": ["universal.br", "Universal.br", "Universal TV"],
    "SONY CHANNEL": ["sony.br", "Sony.br", "Sony Channel", "Sony"],
    "SONY": ["sony.br", "Sony.br", "Sony Channel", "Sony"],
    "WARNER": ["warnerchannel.br", "Warner.br", "Warner Channel", "Warner"],
    "WARNER CHANNEL": ["warnerchannel.br", "Warner.br", "Warner Channel", "Warner"],
    "WARNER TV": ["warnerchannel.br", "Warner.br", "Warner TV", "Warner"],
    "TNT": ["tnt.br", "TNT.br", "TNT"],
    "TNT SERIES": ["tntseries.br", "TNTSeries.br", "TNT Séries", "TNT Series"],
    "TNT NOVELAS": ["tnt.novelas", "TNTNovelas.br", "auto.tntnovelas", "TNT Novelas"],
    "ADULT SWIM": ["adult.swim", "Adult.Swim.HD.br", "auto.adultswim", "Adult Swim"],
    "ADULT SWIN": ["adult.swim", "Adult Swim"],
    "4DULT SWIN": ["adult.swim", "Adult Swim"],
    "GLOBOPLAY NOVELAS": ["viva.br", "Viva.br", "Globoplay Novelas", "VIVA"],
    "VIVA": ["viva.br", "Viva.br", "VIVA", "Globoplay Novelas"],
    "LOVE NATURE": ["LoveNature.br", "lovenature.br", "Love Nature", "Love Nature 4K"],
    "LOVENATURE": ["LoveNature.br", "lovenature.br", "Love Nature", "Love Nature 4K"],
    "H2": ["History2.br", "history.2.br", "History 2", "H2"],
    "HISTORY 2": ["History2.br", "history.2.br", "History 2", "H2"],
    "HISTORY": ["HistoryChannel.br", "history.br", "History Channel", "History"],
    "HISTORY CHANNEL": ["HistoryChannel.br", "history.br", "History Channel", "History"],
    "CANAL OFF": ["off.br", "Off.br", "OFF", "Canal OFF"],
    "OFF": ["off.br", "Off.br", "OFF", "Canal OFF"],
    "FUTURA": ["futura.br", "FUTURA", "CANAL FUTURA"],
    "CANAL FUTURA": ["futura.br", "FUTURA", "CANAL FUTURA"],
    "SPORTV": ["sportv.1", "SporTV.br", "sportv.br", "SporTV 1", "SporTV"],
    "SPORTV 1": ["sportv.1", "SporTV.br", "sportv.br", "SporTV 1", "SporTV"],
    "SPORTV 2": ["Sportv2.br", "sportv2.br", "SPORTV 2", "SporTV 2"],
    "SPORTV 3": ["SporTV3.br", "sportv3.br", "SPORTV 3", "SporTV 3"],
    "PREMIERE CLUBES": ["PremiereClubes.br", "premiere.clubes.br", "PREMIERE CLUBES", "Premiere Clubes", "Premiere 1"],
    "PREMIERE 1": ["PremiereClubes.br", "premiere.clubes.br", "PREMIERE CLUBES", "Premiere Clubes"],
    "PREMIERE": ["PremiereClubes.br", "premiere.clubes.br", "PREMIERE CLUBES"],
    "JOVEM PAN": ["JovemPanNews.br", "jovem.pan.news.br", "Jovem Pan News", "JOVEM PAN"],
    "JOVEM PAN NEWS": ["JovemPanNews.br", "jovem.pan.news.br", "Jovem Pan News"],
    "JOVEN PAN NEWS": ["JovemPanNews.br", "jovem.pan.news.br", "Jovem Pan News"],
    "CNN BRASIL": ["cnn.brasil.br", "cnnbrasil.br", "CNN Brasil"],
    "CNN ESPANHOL": ["cnn.espanhol", "CNN ESPANHOL", "CNN EN ESPANOL"],
    "CNN EN ESPANOL": ["cnn.espanhol", "CNN ESPANHOL", "CNN EN ESPANOL"],
    "CNBC BRASIL": ["timesbrasil.br", "CNBC BRASIL", "TIMES BRASIL", "TIMES BRASIL CNBC"],
    "TIMES BRASIL": ["timesbrasil.br", "CNBC BRASIL", "TIMES BRASIL", "TIMES BRASIL CNBC"],
    "TIMES BRASIL CNBC": ["timesbrasil.br", "CNBC BRASIL", "TIMES BRASIL", "TIMES BRASIL CNBC"],
    "REDE TV": ["redetv.br", "REDETV", "REDE TV", "REDETV!"],
    "REDETV": ["redetv.br", "REDETV", "REDE TV", "REDETV!"],
    "REDE CNT": ["rede.cnt", "cnt.br", "REDE CNT", "CNT"],
    "CNT": ["rede.cnt", "cnt.br", "REDE CNT", "CNT"],
    "TV ASSEMBLEIA": ["tv.assembleia", "TV ASSEMBLEIA", "ASSEMBLEIA LEGISLATIVA"],
    "ASSEMBLEIA LEGISLATIVA": ["tv.assembleia", "TV ASSEMBLEIA", "ASSEMBLEIA LEGISLATIVA"],
    "AGROMAIS": ["agromais.br", "AGROMAIS", "AGRO MAIS", "AGRO+"],
    "AGRO": ["agromais.br", "AGROMAIS", "AGRO MAIS", "AGRO+"],
    "AGRO PLUS": ["agromais.br", "AGROMAIS", "AGRO MAIS", "AGRO+"],
    "USA NETWORK": ["usanetwork.br", "USA Network", "GB USA", "SYFY"],
    "GB USA": ["usanetwork.br", "USA Network", "GB USA"],
    "USA": ["usanetwork.br", "USA Network"],
    "BAND NEWS": ["BandNews.br", "BAND NEWS", "Band News", "bandnews.br"],
    "CARTOON NETWORK": ["CartoonNetwork.br", "CARTOON", "Cartoon Network"],
    "CARTOON": ["CartoonNetwork.br", "CARTOON", "Cartoon Network"],
    "FOOD NETWORK": ["FoodNetwork.br", "Food Network", "Foodnetworkhd.br"],
    "GLOBO SP": ["gb.sp", "globo.sao.paulo", "GB SP", "Globo SP", "Globo São Paulo"],
    "GLOBO SAO PAULO": ["globo.sao.paulo", "gb.sp", "Globo São Paulo", "GB SP"],
    "GLOBO RJ": ["gb.rj", "globo.rio", "GB RJ", "Globo RJ", "Globo Rio"],
    "GLOBO RIO": ["globo.rio", "gb.rj", "Globo Rio", "GB RJ"],
    "GLOBO MINAS": ["gb.minas", "GB MINAS", "Globo Minas"],
    "GLOBO BELO HORIZONTE": ["GLOBOBELOHORIZONTE", "gb.minas", "GLOBO BELO HORIZONTE", "GB MINAS"],
    "GLOBO NORDESTE": ["gb.nordeste", "globo.recife", "GB NORDESTE", "GLOBO TV NORDESTE", "Globo Nordeste"],
    "GLOBO PERNAMBUCO": ["globo.pernambuco", "gb.nordeste", "GLOBO PERNAMBUCO", "GB NORDESTE"],
    "GLOBO TV NORDESTE": ["globo.tv.nordeste", "gb.nordeste", "GLOBO TV NORDESTE", "GB NORDESTE"],
    "GLOBO BRASILIA": ["globo.brasilia", "GLOBO BRASÍLIA", "Globo Brasilia", "GB BRASILIA"],
    "GLOBO REDE BAHIA": ["globo.rede.bahia", "gb.tv.bahia", "globo.bahia", "Globo Rede Bahia", "GB TV BAHIA"],
    "GLOBO TV BAHIA": ["gb.tv.bahia", "globo.bahia", "GB TV BAHIA", "GLOBO TV BAHIA"],
    "GLOBO RBS PORTO ALEGRE": ["gb.rbs.porto.alegre", "globo.rbs.tv.porto.alegre", "GB RBS PORTO ALEGRE", "Globo RBS TV Porto Alegre"],
    "GLOBO RBS TV PORTO ALEGRE": ["globo.rbs.tv.porto.alegre", "gb.rbs.porto.alegre", "Globo RBS TV Porto Alegre", "GB RBS PORTO ALEGRE"],
    "RBS PASSO FUNDO GLOBO": ["rbs.passo.fundo.globo", "rbs.tv.passo.fundo", "globo.rbs.passo.fundo", "RBS PASSO FUNDO GLOBO", "RBS TV PASSO FUNDO"],
    "RBS CAXIAS": ["rbs.caxias", "rbs.caxias.do.sul", "rbs.tv.caxias.do.sul", "RBS CAXIAS", "RBS TV CAXIAS DO SUL"],
    "GLOBO RPC CURITIBA": ["gb.rpc.curitiba", "globo.rpc.tv.curitiba", "GB RPC CURITIBA", "Globo RPC TV Curitiba"],
    "GLOBO RPC TV CURITIBA": ["globo.rpc.tv.curitiba", "gb.rpc.curitiba", "Globo RPC TV Curitiba", "GB RPC CURITIBA"],
    "GLOBO TV DIARIO": ["tv.diario.mogi.das.cruzes.br", "globo.diario.mogi.das.cruzes", "GLOBOTVDIARIO"],
    "GLOBO TV DIARIO MOGI DAS CRUZES": ["tv.diario.mogi.das.cruzes.br", "globo.diario.mogi.das.cruzes", "TV DIARIO MOGI DAS CRUZES"],
    "GLOBO TV INTEG JUIZ DE FORA": ["tv.integracao.juiz.de.fora.br", "GLOBOTVINTEGJUIZDEFORA", "globo.integ.juiz.de.fora", "TV INTEGRAÇÃO JUIZ DE FORA"],
    "GLOBO TV INTEGRACAO JUIZ DE FORA": ["tv.integracao.juiz.de.fora.br", "globo.integ.juiz.de.fora", "GLOBOTVINTEGJUIZDEFORA", "TV INTEGRAÇÃO JUIZ DE FORA"],
    "TV INTEGRACAO JUIZ DE FORA": ["tv.integracao.juiz.de.fora.br", "globo.integ.juiz.de.fora", "TV INTEGRAÇÃO JUIZ DE FORA"],
    "GLOBO TV VANG S J CAMPOS": ["GLOBOTVVANGSJCAMPOS", "globo.vang.s.j.campos", "tv.vanguarda.s.j.campos", "Globo TV Vanguarda S J dos Campos"],
    "GLOBO TV VANGUARDA S J DOS CAMPOS": ["globo.tv.vanguarda.s.j.dos.campos", "tv.vanguarda.s.j.campos", "Globo TV Vanguarda S J dos Campos"],
    "GLOBO VERDES MARES": ["globo.verdes.mares", "gb.tv.verdes.mares", "GLOBO VERDES MARES", "GB TV VERDES MARES"],
    "GLOBO TV VERDES MARES": ["gb.tv.verdes.mares", "globo.verdes.mares", "GB TV VERDES MARES", "GLOBO VERDES MARES"],
    "RECORD SP": ["recordtv.sp", "RECORDTV SP", "Record SP", "RecordTV SP"],
    "RECORD TV SP": ["recordtv.sp", "RECORDTV SP", "Record SP", "RecordTV SP"],
    "RECORD RJ": ["recordtv.rj", "record.rio", "RECORDTV RJ", "Record RJ"],
    "RECORD TV RJ": ["recordtv.rj", "record.rio", "RECORDTV RJ", "Record RJ"],
    "RECORD BRASILIA": ["record.brasilia", "RECORD BRASILIA", "RecordTV Brasilia"],
    "RECORD TV BRASILIA": ["record.brasilia", "RECORD BRASILIA", "RecordTV Brasilia"],
    "RECORD GOIAS": ["recordtv.goias", "RECORDTV GOIAS", "Record Goias"],
    "RECORD TV GOIAS": ["recordtv.goias", "RECORDTV GOIAS", "Record Goias"],
    "RECORD MANAUS": ["recordtv.manaus", "RECORDTV MANAUS", "Record Manaus"],
    "RECORD TV NEWS": ["Recordnews.br", "RECORD NEWS", "Record News", "recordnews.br"],
    "BAND TV SP": ["band.sp", "BAND SP", "Band SP"],
    "BAND TV RJ": ["band.rj", "BAND RJ", "Band RJ"],
    "BAND TV RS": ["band.rs", "BAND RS", "Band RS"],
    "BAND TV PR": ["band.parana", "band.pr", "BAND PARANA", "Band Parana"],
    "BAND TV PARANA": ["band.parana", "band.pr", "BAND PARANA", "Band Parana"],
    "BAND TV MINAS": ["band.tv.minas", "band.mg", "BAND TV MINAS", "Band Minas"],
    "BAND TV GOIANIA": ["band.tv.goiania", "BAND TV GOIANIA", "Band Goiania"],
    "BAND TV CAMPINAS": ["band.campinas", "BAND CAMPINAS", "Band Campinas"],
    "BAND TV NEWS": ["BandNews.br", "BAND NEWS", "Band News", "bandnews.br"],
    "BAND TV SPORTS": ["BandSports.br", "BAND SPORTS", "BandSports", "bandsports.br"],
    "BANDSPORTS": ["BandSports.br", "BAND SPORTS", "BandSports", "bandsports.br"],
    "SBT TV SP": ["sbt.sp", "SBT SP", "SBT"],
    "SBT TV RJ": ["sbt.rj", "SBT RJ", "SBT Rio"],
    "SBT TV RS": ["sbt.rs", "SBT RS", "SBT TV RBS"],
    "SBT TV RBS": ["sbt.rs", "SBT RS", "SBT TV RBS"],
    "SBT TV BRASILIA": ["sbt.brasilia", "SBT BRASILIA"],
    "SBT TV HD PIAUI": ["SBT TV PIAUI"],
    "SBT TV HD RN": ["SBT TV RN"],
}


def norm_lookup_key(title: str) -> str:
    s = html.unescape(title or "").replace("\xa0", " ").replace("\u200b", "").replace("\ufeff", "")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).upper()
    s = re.sub(r"[^A-Z0-9]+", " ", s)
    s = re.sub(r"\b0+(\d+)\b", r"\1", s)
    return " ".join(s.split())


def clean_channel_title_for_epg(raw_name: str) -> str:
    """Limpa todas as tags de resolução, codec, servidor (BR2), [P], (Eventos), ² do nome do canal, preservando numeração real."""
    s = html.unescape(raw_name or "").replace("\xa0", " ").replace("\u200b", "").replace("\ufeff", "")
    s = re.sub(r"\[\s*\]", " ", s)
    s = re.sub(r"\.(?:br|us|uk|pt|ar|mx|cl|co|pe|ca|latam|int|bt)$", " ", s.strip(), flags=re.I)
    s = re.sub(r"(?<=[A-Za-z0-9])(4K|8K|UHD|FHDR|FHD|(?<![Ff])HD|SD)\b", r" \1", s, flags=re.I)
    s = re.sub(r"(?<=[A-Za-z0-9])(?:BR\d+|SRV\d+|OP\d+)\b", " ", s, flags=re.I)
    s = re.sub(
        r"\(\s*(?:BR\s*\d*|SRV\s*\d*|OP[CÇ][AÃ]O\s*\d*|OP\d*|EVENTOS?|PPV|BACKUP|BKP|ALT|ALTERNATIVO|FHDR|FHD|HD|SD|4K|8K|UHD|H\.?26[45]|HEVC|LEG|DUB|DUAL)\s*\)",
        " ",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"\[\s*(?:H\.?26[45]|HEVC|P|BR\s*\d*|SRV\s*\d*|OP\d*|FHDR|FHD|HD|SD|4K|8K|UHD|ALT|BACKUP|BKP|LEG|DUB|DUAL)\s*\]",
        " ",
        s,
        flags=re.I,
    )
    s = re.sub(r"\[\s*(\d+)\s*\]", r" \1 ", s)
    s = re.sub(r"[¹²³⁴⁵⁶⁷⁸⁹⁰ᴴᴰ~*]+", " ", s)
    s = re.sub(
        r"\b(?:FHDR|FHD|UHD|4K|8K|HD|SD|H\.?265|H\.?264|HEVC|AVC|1080P|1080I|720P|60FPS|LEG|LEGENDADO|DUB|DUBLADO|DUAL|ALT|ALTERNATIVO|BACKUP|BKP|BR\d+|SRV\d+|OP\d+|1X)\b",
        " ",
        s,
        flags=re.I,
    )
    s = re.sub(r"\s+F$", "", s.strip(), flags=re.I)
    return norm_lookup_key(s)


def build_br_headers(ua: str, host_url: str = "") -> dict[str, str]:
    fake_ip = random.choice(BR_RESIDENTIAL_IPS)
    headers = {
        "User-Agent": ua,
        "Accept": "*/*",
        "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8",
        "X-Forwarded-For": fake_ip,
        "X-Real-IP": fake_ip,
        "CF-Connecting-IP": fake_ip,
        "True-Client-IP": fake_ip,
        "Client-IP": fake_ip,
        "Connection": "keep-alive",
    }
    if host_url:
        parsed = urllib.parse.urlparse(host_url)
        headers["Referer"] = f"{parsed.scheme}://{parsed.netloc}/"
    return headers


# --------------------------------------------------------------------------- rede
# 403 igual para todos os User-Agents = bloqueio no servidor por IP/ASN (datacenter) ou por país. Cabeçalhos como
# X-Forwarded-For NÃO mudam isso: o provedor vê o IP real da conexão. O que funciona é sair por outro IP:
# runner próprio (self-hosted), ou proxy/VPN seu (M3U_PROXY_<n> por lista, ou BR_PROXY para todas).
PROXY_MODE = os.environ.get("PROXY_MODE", "fallback").strip().lower()      # fallback = direto primeiro | always = só proxy
UA_TRIES_PER_ROUTE = max(1, int(os.environ.get("UA_TRIES_PER_ROUTE", "2")))  # 403 repetido não depende do UA
_ACTIVE_PROXY = os.environ.get("BR_PROXY", "").strip()
_DIAG_DONE: set[str] = set()
_EGRESS_INFO: dict[str, str] = {}


_ACTIVE_LIST = 1
# Gist sem credenciais: as URLs de stream saem como __HOST__/live/__USER__/__PASS__/<id>.ts e o Worker troca pelos
# dados de quem pediu o /get.php. Assim o Gist (e o arquivo que o Worker entrega) não carrega a senha do provedor.
NO_CREDENTIALS_IN_GIST = os.environ.get("NO_CREDENTIALS_IN_GIST", "1").strip().lower() in {"1", "true", "yes"}
_RE_CRED_STREAM = re.compile(r"^https?://[^/]+(?:/[^/]+)*?/(live|movie|series)/[^/]+/[^/]+/(.+)$", re.IGNORECASE)


def public_stream_url(url: str) -> str:
    if not NO_CREDENTIALS_IN_GIST:
        return url
    m = _RE_CRED_STREAM.match(url)
    return f"__HOST__/{m.group(1).lower()}/__USER__/__PASS__/{m.group(2)}" if m else url


def path_prefix(path: str) -> str:
    """Caminho antes de get.php/player_api.php. Com o Worker como fonte o número da lista vem no caminho (/4/get.php)
    e precisa ser mantido nas chamadas da API, senão o Worker interpreta como a lista 1."""
    for tail in ("/get.php", "/player_api.php"):
        if path.endswith(tail):
            return path[: -len(tail)].rstrip("/")
    return path.rstrip("/") if path not in ("", "/") else ""


def upstream_host_override() -> str:
    """UPSTREAM_HOST_<n>: fixa o host real do provedor no mapa (necessário quando a URL da lista aponta para o
    seu Worker em vez do provedor, para o Worker não redirecionar para si mesmo)."""
    return os.environ.get(f"UPSTREAM_HOST_{_ACTIVE_LIST}", "").strip().rstrip("/")


def set_active_list(i: int) -> None:
    """Proxy da lista i: M3U_PROXY_<i> se existir, senão BR_PROXY."""
    global _ACTIVE_PROXY, _ACTIVE_LIST
    _ACTIVE_LIST = i
    _ACTIVE_PROXY = os.environ.get(f"M3U_PROXY_{i}", "").strip() or os.environ.get("BR_PROXY", "").strip()


def create_http_client(proxy: str = "") -> requests.Session:
    if cloudscraper is not None:
        session = cloudscraper.create_scraper(
            browser={"browser": "chrome", "platform": "windows", "mobile": False}
        )
    else:
        session = requests.Session()
    if proxy:
        session.proxies = {"http": proxy, "https": proxy}
    return session


def _routes() -> list[tuple[str, str]]:
    relay = os.environ.get("M3U_RELAY_URL", "").strip()
    rotas: list[tuple[str, str]] = [("direto", "")]
    if relay:
        rotas.append(("relay", relay))
    if _ACTIVE_PROXY:
        rotas.append(("proxy", _ACTIVE_PROXY))
    if PROXY_MODE == "always" and len(rotas) > 1:
        rotas = rotas[1:]
    return rotas


def _url_secrets(url: str) -> list[str]:
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    vals = [v for k in ("username", "password") for v in q.get(k, []) if v]
    return vals + [urllib.parse.quote(v, safe="") for v in vals]


def _redact(text: str, secrets: list[str]) -> str:
    for sec in sorted(set(secrets), key=len, reverse=True):
        text = text.replace(sec, "***")
    return text


def _egress_info() -> str:
    """IP/ASN de saída do runner (só em falha), para saber se é IP de datacenter."""
    if "v" not in _EGRESS_INFO:
        try:
            j = requests.get("https://ipinfo.io/json", timeout=6).json()
            _EGRESS_INFO["v"] = f"{j.get('ip', '?')} | {j.get('org', '?')} | {j.get('country', '?')}"
        except Exception:
            _EGRESS_INFO["v"] = "indisponível"
    return _EGRESS_INFO["v"]


_CF_CODES = {
    "1005": "o dono do site bloqueou o ASN (rede) deste IP: típico de datacenter/GitHub",
    "1006": "o IP foi banido pelo dono do site", "1007": "o IP foi banido pelo dono do site", "1008": "o IP foi banido pelo dono do site",
    "1009": "o dono do site bloqueou o PAÍS/região deste IP",
    "1010": "assinatura do cliente (navegador/bot) bloqueada",
    "1015": "limite de requisições (rate limit): espere ou reduza a frequência",
    "1020": "uma regra de firewall (WAF) do provedor bloqueou esta requisição (IP/ASN/país/bot)",
}


def cloudflare_reason(resp) -> str:
    """Se a resposta é uma página de bloqueio da Cloudflare, devolve o motivo legível ('' se não for)."""
    hdr = {k.lower(): v for k, v in resp.headers.items()}
    raw = (getattr(resp, "text", "") or "")
    is_cf = "cloudflare" in hdr.get("server", "").lower() or "cf-ray" in hdr or "cloudflare" in raw[:6000].lower()
    if not is_cf:
        return ""
    if hdr.get("cf-mitigated") == "challenge" or "Just a moment" in raw[:3000]:
        return "desafio anti-bot da Cloudflare (JS/captcha): o cloudscraper tenta resolver; se persistir, use outro IP"
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw))                  # o código fica dentro de <span>
    m = re.search(r"(?:error(?:\s+code)?|code)\s*:?\s*(1\d{3})\b", text, re.IGNORECASE) or re.search(r"\b(10[0-2]\d)\b", text)
    if m:
        return f"Cloudflare erro {m.group(1)}: {_CF_CODES.get(m.group(1), 'acesso negado pelo firewall do site')}"
    t = re.search(r"<title>(.*?)</title>", raw, re.IGNORECASE | re.DOTALL)
    h = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.IGNORECASE | re.DOTALL)
    dica = " | ".join(re.sub(r"<[^>]+>|\s+", " ", x.group(1)).strip()[:70] for x in (t, h) if x)
    return f"Cloudflare bloqueou o acesso (sem código legível; título/cabeçalho: {dica or 'vazio'})"


def _print_block_diagnostics(url: str, attempts: list[str], last_resp, secrets: list[str]) -> None:
    host = urllib.parse.urlparse(url).netloc
    if host in _DIAG_DONE:
        return
    _DIAG_DONE.add(host)
    print(f"  -> ⚠ Diagnóstico de acesso a {host}:")
    print(f"       tentativas: {' | '.join(attempts)}")
    if last_resp is not None:
        hdr = {k.lower(): v for k, v in last_resp.headers.items()}
        extras = {k: hdr[k] for k in ("server", "cf-ray", "via", "x-cache", "content-type") if k in hdr}
        prev = _redact((last_resp.text or "").strip()[:100].replace("\n", " "), secrets)
        print(f"       resposta: HTTP {last_resp.status_code} {extras} início do corpo: {prev!r}")
        cf = cloudflare_reason(last_resp)
        if cf:
            print(f"       => {cf}")
    print(f"       IP de saída do runner: {_egress_info()}")
    codes = " ".join(attempts)
    if "403" in codes or "401" in codes:
        print("       => 403/401 em todos os User-Agents: o provedor bloqueia o IP/ASN do runner (datacenter) ou o país. "
              "Soluções: runner self-hosted na sua rede, ou proxy/VPN próprio em M3U_PROXY_<n> / BR_PROXY.")
    elif "Timeout" in codes or "ConnectionError" in codes:
        print("       => timeout/conexão: porta ou IP filtrado para o runner (a porta não padrão, ex. :8880, costuma ser filtrada).")


def request_with_bypass(url: str, stream: bool = False, timeout: int = 45) -> requests.Response:
    secrets = _url_secrets(url)
    attempts: list[str] = []
    last_resp = None
    for label, proxy in _routes():
        session = create_http_client(proxy if label == "proxy" else "")
        blocked = 0
        for ua in IPTV_USER_AGENTS:
            headers = build_br_headers(ua, url)
            tag = f"{label}/{ua.split('/')[0][:12]}"
            try:
                if label == "relay":
                    relay_headers = {"X-Relay-Token": os.environ.get("M3U_RELAY_TOKEN", ""), "X-Relay-UA": ua,
                                     "User-Agent": "iptv-sync"}
                    resp = session.post(proxy, json={"url": url}, headers=relay_headers, timeout=timeout)
                    final = resp.headers.get("x-upstream-url", "")
                    if final:
                        resp.url = final          # o resto do script deduz o host real pelo resp.url
                    up = resp.headers.get("x-upstream-status", "")
                    if up.isdigit() and int(up) != 200:
                        resp.status_code = int(up)
                else:
                    resp = session.get(url, headers=headers, stream=stream, timeout=timeout, allow_redirects=True)
            except Exception as exc:
                attempts.append(f"{tag}: {type(exc).__name__}")
                continue
            if resp.status_code == 200:
                if label != "direto":
                    print(f"     (acesso via {label})")
                return resp
            attempts.append(f"{tag}: {resp.status_code}")
            last_resp = resp
            blocked = blocked + 1 if resp.status_code in (401, 403) else 0
            if blocked >= UA_TRIES_PER_ROUTE:      # mesmo 403 com UAs diferentes: o UA não é o problema
                break
    _print_block_diagnostics(url, attempts, last_resp, secrets)
    raise RuntimeError(f"Acesso negado/falhou ({'; '.join(attempts[-4:])})")


def infer_fallback_channel_group(channel_name: str, current_group: str) -> str:
    if current_group and "COMPLETO" not in current_group.upper():
        return current_group

    n = norm_lookup_key(channel_name)
    if channel_name.upper().strip().startswith("24H") or " 24H" in n:
        return "Canais ⫸ 24 Horas"
    if any(w in n for w in ("PREMIERE", "SPORTV", "ESPN", "COMBATE", "BANDSPORTS", "BAND SPORTS", "DAZN", "CAZE", "GOAT", "NOSSO FUTEBOL", "PARAMOUNT", "NBA", "NFL", "UFC", "FIGHT", "CONMEBOL", "PAULISTAO", "BRASILEIRAO", "LALIGA", "BUNDESLIGA", "SPORTYNET", "NSPORTS", "XSPORTS")):
        return "Canais ⫸ Esportes⚽"
    if any(w in n for w in ("GLOBO ", "SBT", "RECORD", "BAND ", "REDETV", "REDE TV", "CULTURA", "TV BRASIL", "TV GAZETA", "TV DIARIO", "REDE VIDA", "APARECIDA", "CANCAO NOVA", "NOVO TEMPO", "EVANGELIZAR", "PAI ETERNO", "REDE GOSPEL", "RIT TV", "REDE CNT", "REDE SUPER", "RBS ", "RPC ")):
        if "NEWS" not in n:
            return "Canais ⫸ Abertos"
    if any(w in n for w in ("HBO", "TELECINE", "MEGAPIX", "TNT ", "SPACE", "CINEMAX", "WARNER", "SONY", "AXN", "UNIVERSAL", "STUDIO UNIVERSAL", "STAR ", "AMC", "PARAMOUNT", "TCM", "CINE SKY", "PRIME BOX", "CURTA", "FILME")):
        if "NOVELA" not in n:
            return "Canais ⫸ Filmes e Séries"
    if any(w in n for w in ("CARTOON", "DISCOVERY KIDS", "GLOOB", "DISNEY", "NICK", "TOONCAST", "RA TIM BUM", "ZOOMOO", "DREAMWORKS", "ANIME", "INFANTIL")):
        return "Canais ⫸ Infantil"
    if any(w in n for w in ("NEWS", "CNN", "JOVEM PAN", "CNBC", "TIMES BRASIL", "BLOOMBERG", "SENADO", "CAMARA", "JUSTICA", "ASSEMBLEIA")):
        return "Canais ⫸ Noticias"
    if any(w in n for w in ("DISCOVERY", "HISTORY", "H2", "ANIMAL PLANET", "NAT GEO", "NATIONAL GEOGRAPHIC", "LOVE NATURE", "SCIENCE", "THEATER", "TURBO", "WORLD", "INVESTIGACAO")):
        return "Canais ⫸ Documentarios"
    return "Canais ⫸ Variedades"


def find_epg_gz_path() -> Path:
    for p in EPG_GZ_CANDIDATES:
        if p.exists() and p.stat().st_size > 100:
            return p
    return EPG_GZ_CANDIDATES[-1]


def load_epg_id_index(epg_path: Path) -> tuple[dict[str, str], dict[str, str]]:
    primary_index: dict[str, str] = {}
    secondary_index: dict[str, str] = {}
    id_to_canonical_name: dict[str, str] = {}

    if not epg_path.exists():
        print(f"Aviso: {epg_path} não encontrado!")
        return primary_index, id_to_canonical_name

    with gzip.open(epg_path, "rb") as f:
        for _event, elem in ET.iterparse(f, events=("end",)):
            tag = elem.tag.rsplit("}", 1)[-1]
            if tag == "channel":
                cid = (elem.attrib.get("id") or "").strip()
                if cid:
                    display_names = [
                        child.text.strip()
                        for child in elem
                        if child.tag.rsplit("}", 1)[-1] == "display-name" and child.text and child.text.strip()
                    ]
                    canon_label = next((d for d in display_names if d != cid), cid)
                    id_to_canonical_name[cid] = canon_label

                    cid_no_br = re.sub(r"\.(?:br|bt)$", "", cid, flags=re.I)
                    cid_clean = clean_channel_title_for_epg(cid_no_br)
                    for k in (
                        norm_lookup_key(cid),
                        norm_lookup_key(cid_no_br),
                        cid_clean,
                        name_key(cid),
                        name_key(cid_no_br),
                        name_key(cid_clean),
                        name_key(normalizar_canal(cid_clean)),
                    ):
                        if k and k not in primary_index:
                            primary_index[k] = cid

                    for dn in display_names:
                        if dn.upper().endswith(" F") or len(dn) < 2:
                            continue
                        dn_clean = clean_channel_title_for_epg(dn)
                        if has_conflicting_channel_number(canon_label, dn_clean):
                            continue
                        dn_no_br = re.sub(r"\.(?:br|bt)$", "", dn, flags=re.I)
                        for k_dn in (
                            norm_lookup_key(dn),
                            norm_lookup_key(dn_no_br),
                            dn_clean,
                            name_key(dn),
                            name_key(dn_clean),
                            name_key(normalizar_canal(dn)),
                            name_key(strip_qualities_keep_case(dn)),
                        ):
                            if k_dn and k_dn not in secondary_index:
                                secondary_index[k_dn] = cid
                elem.clear()

    merged = {**secondary_index, **primary_index}
    print(f"✓ Índice EPG de Alta Precisão carregado de {epg_path} ({len(primary_index)} IDs primários, {len(merged)} chaves totais).")
    return merged, id_to_canonical_name


def is_orig_tvg_id_poisoned(channel_name: str, clean_ch_name: str, orig_id: str) -> bool:
    oid = orig_id.lower().strip()
    if not oid or not is_smart_tv_safe_id(orig_id):
        return True
    if re.match(r"^[0-9a-f]{8}-[0-9a-f]{4}-", oid):
        return True
    if has_conflicting_region(channel_name, orig_id):
        return True
    oid_no_br = re.sub(r"\.(?:br|bt)$", "", oid, flags=re.I)
    oid_clean = clean_channel_title_for_epg(oid_no_br)
    if has_conflicting_channel_number(channel_name, oid_clean):
        return True
    if oid == "agromais.br" and "AGRO" not in clean_ch_name:
        return True
    if oid == "globonews.br" and "GLOBO NEWS" not in clean_ch_name and "GLOBONEWS" not in clean_ch_name and "GB NEWS" not in clean_ch_name:
        return True
    if oid in {"globosp.br", "gb.sp"} and clean_ch_name not in {"GLOBO SP", "GB SP", "GLOBO SAO PAULO", "GLOBO", "TV GLOBO"}:
        return True
    if "recordtvbras" in oid and "BRASILIA" not in clean_ch_name and clean_ch_name != "RECORD":
        return True
    if oid == "sbt.br" and clean_ch_name not in {"SBT", "SBT SP", "SBT TV SP"}:
        return True
    if oid == "band.br" and clean_ch_name not in {"BAND", "BAND SP", "BAND TV SP"}:
        return True
    if oid == "tv.diario.br" and ("GLOBO" in clean_ch_name or "MOGI" in clean_ch_name):
        return True
    return False


def resolve_best_tvg_id(
    channel_name: str,
    original_tvg_id: str,
    epg_index: dict[str, str],
    id_to_canonical_name: dict[str, str],
) -> str:
    if _RE_NO_EPG_CHANNEL.search(channel_name):
        return ""

    if extract_foreign_country_code(channel_name):
        return ""

    clean_title = clean_channel_title_for_epg(channel_name)
    stripped_title = clean_channel_title_for_epg(strip_qualities_keep_case(channel_name))
    norm_canon_title = clean_channel_title_for_epg(normalizar_canal(channel_name))

    def _valid_candidate_id(cand_id: str) -> bool:
        if not cand_id or not is_smart_tv_safe_id(cand_id):
            return False
        canon_target_name = id_to_canonical_name.get(cand_id, cand_id)
        if has_conflicting_region(channel_name, canon_target_name):
            return False
        return not has_conflicting_channel_number(channel_name, canon_target_name)

    for lookup_title in dict.fromkeys([clean_title, stripped_title, norm_canon_title]):
        if lookup_title in CHANNEL_SYNONYMS:
            for syn in CHANNEL_SYNONYMS[lookup_title]:
                for k_syn in (norm_lookup_key(syn), name_key(syn), clean_channel_title_for_epg(syn)):
                    if k_syn and k_syn in epg_index:
                        found_id = epg_index[k_syn]
                        if _valid_candidate_id(found_id):
                            return found_id

    no_tv_mid = re.sub(r"^(GLOBO|SBT|RECORD|BAND)\s+TV\s+", r"\1 ", stripped_title)

    for candidate in dict.fromkeys([
        clean_title,
        stripped_title,
        no_tv_mid,
        strip_qualities_keep_case(channel_name),
        normalizar_canal(channel_name),
        normalizar_canal(stripped_title),
        normalizar_canal(no_tv_mid),
    ]):
        for k in (norm_lookup_key(candidate), name_key(candidate)):
            if k and k in epg_index:
                found_id = epg_index[k]
                if _valid_candidate_id(found_id):
                    return found_id

    if original_tvg_id and not is_orig_tvg_id_poisoned(channel_name, stripped_title, original_tvg_id):
        orig_no_br = re.sub(r"\.(?:br|bt)$", "", original_tvg_id.strip(), flags=re.I)
        for k_id in (
            norm_lookup_key(original_tvg_id),
            norm_lookup_key(orig_no_br),
            clean_channel_title_for_epg(orig_no_br),
            name_key(original_tvg_id),
            name_key(orig_no_br),
        ):
            if k_id and k_id in epg_index:
                found_id = epg_index[k_id]
                if _valid_candidate_id(found_id):
                    return found_id

    return ""


SMOKE_TEST = os.environ.get("SMOKE_TEST", "1").strip().lower() in {"1", "true", "yes"}


def smoke_test_stream(host: str, q_user: str, q_pwd: str, sid: str) -> str:
    url = f"{host}/live/{q_user}/{q_pwd}/{sid}.ts"
    try:
        with requests.get(url, stream=True, timeout=(8, 12), allow_redirects=True,
                          headers={"User-Agent": IPTV_USER_AGENTS[0]}) as r:
            first = next(r.iter_content(chunk_size=1024), b"")
            return f"stream {sid}: HTTP {r.status_code} | {r.headers.get('Content-Type', '?')} | {len(first)} bytes"
    except Exception as exc:  # noqa: BLE001
        return f"stream {sid}: falhou ({type(exc).__name__})"


def build_direct_m3u_playlist(
    url: str,
    epg_index: dict[str, str],
    id_to_canonical_name: dict[str, str],
    epg_public_url: str,
    full_out_path: Path,
    live_only_out_path: Path,
    xtream_map_out_path: Path,
) -> tuple[int, int]:
    """Baixa uma lista .M3U direta (ou fallback de m3u_plus), ignora VODs (/movie/, /series/), recalibra tvg-id e preserva catchup."""
    parsed = urllib.parse.urlparse(url)
    source_host = f"{parsed.scheme}://{parsed.netloc}"
    print(f"  -> Baixando lista M3U direta de {source_host}...")

    resp = request_with_bypass(url, timeout=60)
    resp.encoding = resp.encoding or "utf-8"
    lines = resp.text.splitlines()

    if not any(l.strip().startswith("#EXTINF") for l in lines):
        preview = (resp.text or "").strip()[:120].replace("\n", " ")
        raise RuntimeError(f"O link direto não retornou um arquivo M3U válido (#EXTINF ausente; início: {preview!r}).")

    header = f'#EXTM3U url-tvg="{epg_public_url}" x-tvg-url="{epg_public_url}"\n' if epg_public_url else "#EXTM3U\n"
    xtream_tvgid_map: dict[str, str] = {"__upstream_host__": upstream_host_override() or source_host}
    live_count = 0
    matched_epg = 0
    vod_skipped = 0
    motivos: Counter = Counter()
    sem_correspondencia: list[str] = []

    pending_extinf: str | None = None
    extra_directives: list[str] = []

    with live_only_out_path.open("w", encoding="utf-8") as live_out:
        live_out.write(header)

        for raw_line in lines:
            line = raw_line.strip()
            if not line or line.startswith("#EXTM3U"):
                continue

            if line.startswith("#EXTINF"):
                pending_extinf = line
                extra_directives = []
                continue

            if line.startswith("#"):
                if pending_extinf is not None:
                    extra_directives.append(line)
                continue

            if pending_extinf is None:
                continue

            stream_url = public_stream_url(line)
            extinf_line = pending_extinf
            pending_extinf = None

            if _RE_VOD_URL.search(stream_url):
                vod_skipped += 1
                continue

            comma_idx = extinf_line.rfind(",")
            if comma_idx == -1:
                continue

            meta_part = extinf_line[:comma_idx]
            ch_name = html.unescape(extinf_line[comma_idx + 1 :].strip())
            if not ch_name:
                continue

            attrs = dict(_RE_M3U_ATTR.findall(meta_part))
            grp = html.unescape(attrs.get("group-title", "").strip())
            if not grp or "COMPLETO" in grp.upper():
                grp = infer_fallback_channel_group(ch_name, grp)

            if REMOVE_ADULT and (ADULT_FILTER_RE.search(grp) or ADULT_FILTER_RE.search(ch_name)):
                continue

            orig_id = attrs.get("tvg-id", "").strip()
            logo = attrs.get("tvg-logo", "").strip()

            best_tvg_id = resolve_best_tvg_id(ch_name, orig_id, epg_index, id_to_canonical_name)
            if best_tvg_id:
                matched_epg += 1
                motivos["com tvg-id (EPG)"] += 1
            elif _RE_NO_EPG_CHANNEL.search(ch_name):
                motivos["sem guia por natureza (24H/loop/Cine/Live)"] += 1
            elif extract_foreign_country_code(ch_name):
                motivos["estrangeiro (EPG é brasileiro)"] += 1
            else:
                motivos["sem correspondência no EPG"] += 1
                if len(sem_correspondencia) < 25:
                    sem_correspondencia.append(ch_name)

            xtream_tvgid_map[norm_lookup_key(ch_name)] = best_tvg_id

            safe_id = best_tvg_id.replace('"', "'")
            safe_name = ch_name.replace('"', "'")
            safe_logo = logo.replace('"', "'")
            safe_grp = grp.replace('"', "'")

            extra_attrs = []
            for k, v in attrs.items():
                if k.lower() not in {"tvg-id", "tvg-name", "tvg-logo", "group-title"}:
                    extra_attrs.append(f'{k}="{v.replace(chr(34), chr(39))}"')
            extra_str = (" " + " ".join(extra_attrs)) if extra_attrs else ""

            live_out.write(
                f'#EXTINF:-1 tvg-id="{safe_id}" tvg-name="{safe_name}" tvg-logo="{safe_logo}" group-title="{safe_grp}"{extra_str},{ch_name}\n'
            )
            for directive in extra_directives:
                live_out.write(f"{directive}\n")
            live_out.write(f"{stream_url}\n")
            live_count += 1

    shutil.copy2(live_only_out_path, full_out_path)
    xtream_map_out_path.write_text(json.dumps(xtream_tvgid_map, ensure_ascii=False), encoding="utf-8")

    if vod_skipped:
        print(f"  -> {vod_skipped} itens VOD/Séries ignorados para manter a lista leve.")
    print("  -> Cobertura de tvg-id por motivo (M3U Direto):")
    for motivo, n in motivos.most_common():
        print(f"       {n:5d}  {motivo} ({100 * n / max(1, live_count):.0f}%)")
    if sem_correspondencia:
        print(f"     sem correspondência (candidatos a alias/dicionário): {', '.join(sem_correspondencia[:15])}")
    return live_count, matched_epg


def build_live_playlists_and_xtream_map(
    url: str,
    epg_index: dict[str, str],
    id_to_canonical_name: dict[str, str],
    epg_public_url: str,
    full_out_path: Path,
    live_only_out_path: Path,
    xtream_map_out_path: Path,
) -> tuple[int, int]:
    """Detecta automaticamente se a URL é Xtream Codes (username/password) ou M3U direto, com fallback para M3U direto."""
    parsed = urllib.parse.urlparse(url)
    query = urllib.parse.parse_qs(parsed.query)
    if "username" not in query or "password" not in query:
        return build_direct_m3u_playlist(
            url, epg_index, id_to_canonical_name, epg_public_url,
            full_out_path, live_only_out_path, xtream_map_out_path,
        )

    user = query["username"][0]
    pwd = query["password"][0]
    q_user, q_pwd = urllib.parse.quote(user, safe=""), urllib.parse.quote(pwd, safe="")
    source_host = f"{parsed.scheme}://{parsed.netloc}"
    api_base = source_host + path_prefix(parsed.path)

    xtream_tvgid_map: dict[str, str] = {
        "__upstream_host__": upstream_host_override() or source_host,
    }

    print(f"  -> Consultando API de Canais Ao Vivo em {api_base}...")
    c_resp = request_with_bypass(
        f"{api_base}/player_api.php?username={q_user}&password={q_pwd}&action=get_live_categories", timeout=30
    )
    if c_resp.url:
        real_parsed = urllib.parse.urlparse(c_resp.url)
        if real_parsed.netloc:
            source_host = f"{real_parsed.scheme}://{real_parsed.netloc}"
            api_base = source_host + path_prefix(real_parsed.path)
            xtream_tvgid_map["__upstream_host__"] = upstream_host_override() or source_host

    try:
        c_live = c_resp.json()
    except ValueError:
        preview = (c_resp.text or "").strip()[:120].replace("\n", " ")
        print(f"  -> ⚠ player_api.php não retornou JSON (início: {preview!r}). Tentando download direto como M3U...")
        return build_direct_m3u_playlist(
            url, epg_index, id_to_canonical_name, epg_public_url,
            full_out_path, live_only_out_path, xtream_map_out_path,
        )

    live_cats = {
        str(c.get("category_id", "")): html.unescape(str(c.get("category_name", "")).strip())
        for c in (c_live if isinstance(c_live, list) else [])
        if isinstance(c, dict) and c.get("category_name")
    }

    s_resp = request_with_bypass(
        f"{api_base}/player_api.php?username={q_user}&password={q_pwd}&action=get_live_streams", timeout=45
    )
    try:
        s_live = s_resp.json()
    except ValueError:
        preview = (s_resp.text or "").strip()[:120].replace("\n", " ")
        print(f"  -> ⚠ get_live_streams não retornou JSON (início: {preview!r}). Tentando download direto como M3U...")
        return build_direct_m3u_playlist(
            url, epg_index, id_to_canonical_name, epg_public_url,
            full_out_path, live_only_out_path, xtream_map_out_path,
        )

    if not isinstance(s_live, list):
        raise RuntimeError("Resposta inválida de get_live_streams.")

    print(f"  -> ✓ {len(live_cats)} categorias e {len(s_live)} canais recebidos via API em segundos!")

    header = f'#EXTM3U url-tvg="{epg_public_url}" x-tvg-url="{epg_public_url}"\n' if epg_public_url else "#EXTM3U\n"
    live_count = 0
    matched_epg = 0
    motivos: Counter = Counter()
    sem_correspondencia: list[str] = []
    amostra_com_epg: list[str] = []

    with live_only_out_path.open("w", encoding="utf-8") as live_out:
        live_out.write(header)

        for ch in s_live:
            if not isinstance(ch, dict):
                continue

            ch_name = html.unescape(str(ch.get("name", "")).strip())
            if not ch_name:
                continue

            cat_id = str(ch.get("category_id", ""))
            grp = live_cats.get(cat_id, "")
            if not grp or "COMPLETO" in grp.upper():
                grp = infer_fallback_channel_group(ch_name, grp)

            if REMOVE_ADULT and (ADULT_FILTER_RE.search(grp) or ADULT_FILTER_RE.search(ch_name)):
                continue

            orig_id = str(ch.get("epg_channel_id") or "").strip()
            sid = str(ch.get("stream_id") or "").strip()
            logo = str(ch.get("stream_icon") or "").strip()

            best_tvg_id = resolve_best_tvg_id(ch_name, orig_id, epg_index, id_to_canonical_name)
            if best_tvg_id:
                matched_epg += 1
                motivos["com tvg-id (EPG)"] += 1
                if len(amostra_com_epg) < 3 and sid:
                    amostra_com_epg.append(sid)
            elif _RE_NO_EPG_CHANNEL.search(ch_name):
                motivos["sem guia por natureza (24H/loop/Cine/Live)"] += 1
            elif extract_foreign_country_code(ch_name):
                motivos["estrangeiro (EPG é brasileiro)"] += 1
            else:
                motivos["sem correspondência no EPG"] += 1
                if len(sem_correspondencia) < 25:
                    sem_correspondencia.append(ch_name)

            xtream_tvgid_map[norm_lookup_key(ch_name)] = best_tvg_id
            if sid:
                xtream_tvgid_map[f"id:{sid}"] = best_tvg_id

            safe_id = best_tvg_id.replace('"', "'")
            safe_name = ch_name.replace('"', "'")
            safe_logo = logo.replace('"', "'")
            safe_grp = grp.replace('"', "'")

            stream_url = public_stream_url(f"{api_base}/live/{q_user}/{q_pwd}/{sid}.ts")
            live_out.write(
                f'#EXTINF:-1 tvg-id="{safe_id}" tvg-name="{safe_name}" tvg-logo="{safe_logo}" group-title="{safe_grp}",{ch_name}\n'
                f"{stream_url}\n"
            )
            live_count += 1

    shutil.copy2(live_only_out_path, full_out_path)
    xtream_map_out_path.write_text(json.dumps(xtream_tvgid_map, ensure_ascii=False), encoding="utf-8")

    print("  -> Cobertura de tvg-id por motivo:")
    for motivo, n in motivos.most_common():
        print(f"       {n:5d}  {motivo} ({100 * n / max(1, live_count):.0f}%)")
    if sem_correspondencia:
        print(f"     sem correspondência (candidatos a alias/dicionário): {', '.join(sem_correspondencia[:15])}")
    if upstream_host_override():
        print("  -> Modo Worker como fonte (UPSTREAM_HOST definido): teste de fumaça de stream ignorado "
              "(o GitHub não alcança o stream; teste no TiviMate).")
    elif SMOKE_TEST and amostra_com_epg:
        print("  -> Teste de fumaça da URL de stream (id numérico + .ts):")
        for sid in amostra_com_epg:
            print("       " + smoke_test_stream(source_host, q_user, q_pwd, sid))
    return live_count, matched_epg


def _git(args: list[str], cwd: Path, secrets: list[str]) -> str:
    """Roda git sem vazar o token em mensagens de erro (a URL do remote leva o token)."""
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        msg = (r.stderr or r.stdout or "").strip()
        for sec in secrets:
            msg = msg.replace(sec, "***")
        raise RuntimeError(f"git {args[0]} falhou: {msg[:300]}")
    return r.stdout


def push_files_to_secret_gist_via_git(generated_files: list[Path], token: str, gist_id: str) -> None:
    """Clona o Gist, atualiza SÓ os arquivos desta execução e envia sem --force.
    Antes: git init + push --force com apenas os arquivos gerados => uma lista bloqueada (403) apagava do Gist
    o lista_N.m3u e o xtream_map_N.json da última execução boa."""
    work_dir = Path(tempfile.mkdtemp(prefix="gist_push_"))
    try:
        base = os.environ.get("GIST_GIT_BASE", "").strip()          # só para testes locais
        repo_url = f"{base}/{gist_id}.git" if base else f"https://x-access-token:{token}@gist.github.com/{gist_id}.git"
        secrets = [token] if token else []
        repo = work_dir / "repo"
        _git(["clone", "--quiet", repo_url, str(repo)], work_dir, secrets)
        _git(["config", "user.name", "github-actions[bot]"], repo, secrets)
        _git(["config", "user.email", "github-actions[bot]@users.noreply.github.com"], repo, secrets)

        for fpath in generated_files:
            shutil.copy2(fpath, repo / fpath.name)
        _git(["add", "--", *[f.name for f in generated_files]], repo, secrets)
        if not _git(["status", "--porcelain"], repo, secrets).strip():
            print("\n✓ Gist já estava atualizado (nenhuma mudança).")
            return
        _git(["commit", "-q", "-m", "Atualiza Canais + Mapa Xtream (Ultra-Rapido sem VOD)"], repo, secrets)
        try:
            _git(["push", "--quiet", "origin", "HEAD"], repo, secrets)
        except RuntimeError:
            _git(["pull", "--rebase", "--quiet", "origin", "HEAD"], repo, secrets)   # outra execução publicou no meio
            _git(["push", "--quiet", "origin", "HEAD"], repo, secrets)
        mantidos = [n for n in _git(["ls-files"], repo, secrets).split() if n not in {f.name for f in generated_files}]
        print(f"\n✓ Gist Secreto ({gist_id}) atualizado; arquivos de outras listas preservados: {len(mantidos)}.")
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)


def load_env_file() -> str:
    """Carrega M3U_URL_n, GIST_TOKEN... de um arquivo local (Termux/PC) sem sobrescrever variáveis já definidas.
    Ordem: $SYNC_ENV_FILE, ~/.config/iptv-sync/env, ./.env. Nunca imprime valores."""
    for cand in (os.environ.get("SYNC_ENV_FILE", ""), str(Path.home() / ".config" / "iptv-sync" / "env"), ".env"):
        if not cand or not Path(cand).is_file():
            continue
        n = 0
        for raw in Path(cand).read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("export "):
                line = line[7:].strip()
            if "=" not in line:
                continue
            k, v = line.split("=", 1)
            k, v = k.strip(), v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            if k and k not in os.environ:
                os.environ[k] = v
                n += 1
        print(f"✓ {n} variáveis carregadas de {cand}")
        return cand
    return ""


def ensure_epg_available() -> None:
    """Rodando fora do GitHub (PC/Termux/runner próprio) não há checkout da branch epg: baixa pelo EPG_PUBLIC_URL."""
    p = find_epg_gz_path()
    url = os.environ.get("EPG_PUBLIC_URL", "").strip()
    if (p.exists() and p.stat().st_size > 100) or not url:
        return
    try:
        r = requests.get(url, timeout=90)
        r.raise_for_status()
        Path("epg.xml.gz").write_bytes(r.content)
        print(f"✓ epg.xml.gz baixado de EPG_PUBLIC_URL ({len(r.content) / 1024 / 1024:.1f} MB).")
    except Exception as exc:
        print(f"Aviso: não consegui baixar o EPG ({type(exc).__name__}).")


def main() -> None:
    load_env_file()
    epg_public_url = os.environ.get("EPG_PUBLIC_URL", "").strip()
    ensure_epg_available()
    epg_path = find_epg_gz_path()
    epg_index, id_to_canonical_name = load_epg_id_index(epg_path)

    out_dir = Path("output_lists")
    out_dir.mkdir(parents=True, exist_ok=True)
    generated_files: list[Path] = []

    for i in range(1, 6):
        url = os.environ.get(f"M3U_URL_{i}", "").strip()
        if not url or not url.startswith("http"):
            continue

        print(f"\nProcessando M3U_URL_{i}...")
        set_active_list(i)
        full_file = out_dir / f"lista_{i}.m3u"
        live_file = out_dir / f"canais_{i}.m3u"
        map_file = out_dir / f"xtream_map_{i}.json"
        try:
            live_cnt, matched_cnt = build_live_playlists_and_xtream_map(
                url, epg_index, id_to_canonical_name, epg_public_url, full_file, live_file, map_file
            )
            if live_cnt == 0:
                print(f"  -> ⚠ M3U_URL_{i} retornou vazia. Pulando.")
                continue

            live_mb = live_file.stat().st_size / (1024 * 1024)
            map_kb = map_file.stat().st_size / 1024
            print(
                f"  -> ✓ [canais_{i}.m3u / lista_{i}.m3u] {live_cnt} Canais ({matched_cnt} com EPG exato) ({live_mb:.2f} MB)\n"
                f"  -> ✓ [xtream_map_{i}.json] Mapa Xtream + Auto-Host gerado ({map_kb:.1f} KB)!"
            )
            generated_files.extend([full_file, live_file, map_file])
        except Exception as e:
            print(f"  -> ❌ Erro na M3U_URL_{i}: {e}")

    if not generated_files:
        raise RuntimeError("Nenhuma lista pôde ser gerada.")

    gist_token = os.environ.get("GIST_TOKEN", "").strip()
    gist_id = os.environ.get("GIST_ID", "").strip()
    if gist_token and gist_id:
        push_files_to_secret_gist_via_git(generated_files, gist_token, gist_id)
    else:
        print("Aviso: Configure GIST_TOKEN e GIST_ID nos Secrets.")


if __name__ == "__main__":
    main()
