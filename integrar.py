"""Integra arquivos ZIP da ANEEL e o recorte histórico do CPC. Python 3.12."""
import csv
import gzip
import hashlib
import itertools
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path
from zipfile import ZipFile

DADOS = Path(__file__).resolve().parent / "dados"
FONTES = {
    "2010-2019": "F01D3EFA6F6FC5970D3BD5BF2F506C14AC0F090957352201E842F9FB508F6C10",
    "2020-2029": "A83E9EE0857C1857352F7F323FB6686EAAA6C62F3C8A33595BD6CA6810912C49",
}


def clima():
    with (DADOS / "oni_v6.csv").open(encoding="utf-8") as f:
        serie = [(r["competencia"], float(r["oni_c"])) for r in csv.DictReader(f)]
    meses = [f"{y}-{m:02}" for y in range(2009, 2027) for m in range(1, 13)]
    assert [mes for mes, _ in serie] == meses[:-2]
    resultado = {}
    def sinal(par):
        return int(par[1] >= 0.5) - int(par[1] <= -0.5)
    for tipo, bloco in itertools.groupby(serie, sinal):
        grupo = list(bloco)
        fase = {1: "El Niño", -1: "La Niña", 0: "Neutra"}[tipo if len(grupo) >= 5 else 0]
        for mes, valor in grupo:
            if "2010-01" <= mes <= "2025-12":
                resultado[mes] = valor, fase
    return resultado


def ler_aneel(pasta, periodo, painel):
    arquivo = pasta / f"indicadores-continuidade-coletivos-{periodo}.zip"
    with arquivo.open("rb") as f:
        resumo = hashlib.file_digest(f, "sha256").hexdigest().upper()
    if resumo != FONTES[periodo]:
        raise ValueError(f"Versão diferente de {periodo}: {resumo}")
    contagem = Counter()
    with ZipFile(arquivo) as z, z.open(z.namelist()[0]) as f:
        campos = next(csv.reader([next(f).decode("utf-8-sig")], delimiter=";"))
        for linha in f:
            if b'"DEC"' not in linha and b'"FEC"' not in linha:
                continue
            registro = next(csv.reader([linha.decode("utf8")], delimiter=";"))
            r = dict(zip(campos, map(str.strip, registro), strict=True))
            indicador = r["SigIndicador"]
            ano, mes = int(r["AnoIndice"]), int(r["NumPeriodoIndice"])
            if indicador not in ("DEC", "FEC") or not (2010 <= ano <= 2025 and 1 <= mes <= 12):
                continue
            chave = (f"{ano}-{mes:02}", r["NumCNPJ"], r["IdeConjUndConsumidoras"])
            valor = r["VlrIndiceEnviado"].replace(",", ".")
            if valor:
                valor = format(Decimal(valor), "f")
            item = painel.setdefault(chave, {"agente": r["SigAgente"]})
            if item["agente"] != r["SigAgente"]:
                raise ValueError((chave, item, r))
            if indicador in item:
                if item[indicador] == valor:
                    contagem["repetições"] += 1
                else:
                    contagem["divergências"] += 1
                    item[indicador] = None
            else:
                item[indicador] = valor
            contagem[indicador] += 1
    print(periodo, contagem)


def conferir():
    """Relê o arquivo entregue e confere chaves, valores e cobertura."""
    oni = clima()
    anterior = None
    grupos = {}
    with gzip.open(DADOS / "continuidade_clima.csv.gz", "rt", encoding="utf8") as f:
        leitor = csv.reader(f)
        next(leitor)
        for mes, cnpj, conjunto, agente, dec, fec, valor, fase in leitor:
            chave = mes, cnpj, conjunto
            assert anterior is None or anterior < chave
            anterior = chave
            assert len(cnpj) == 14 and conjunto and oni[mes] == (float(valor), fase)
            assert all(float(v) >= 0 for v in (dec, fec) if v)
            meses, totais = grupos.setdefault((cnpj, agente), (set(), Counter()))
            meses.add(mes)
            totais["linhas"] += 1
            totais["sem_dec"] += not dec
            totais["sem_fec"] += not fec
    with (DADOS / "cobertura.csv").open("w", encoding="utf8", newline="") as f:
        saida = csv.writer(f)
        saida.writerow("cnpj,agente,inicio,fim,meses,linhas,sem_dec,sem_fec".split(","))
        for chave, (meses, totais) in sorted(grupos.items()):
            saida.writerow([*chave, min(meses), max(meses), len(meses),
                            totais["linhas"], totais["sem_dec"], totais["sem_fec"]])


def integrar(pasta):
    oni = clima()
    painel = {}
    for periodo in FONTES:
        ler_aneel(pasta, periodo, painel)
    assert set(k[0] for k in painel) == set(oni)
    print("Fases por mês", Counter(fase for _, fase in oni.values()))
    with gzip.open(DADOS / "continuidade_clima.csv.gz", "wt", encoding="utf8", newline="") as f:
        saida = csv.writer(f)
        saida.writerow("competencia,cnpj,conjunto,agente,dec_h,fec,oni_c,fase".split(","))
        for chave in sorted(painel):
            r = painel[chave]
            saida.writerow([*chave, r["agente"], r.get("DEC"), r.get("FEC"), *oni[chave[0]]])
    print("Linhas", len(painel), "ausências", {i: sum(not r.get(i) for r in painel.values()) for i in ("DEC", "FEC")})


if __name__ == "__main__":
    integrar(Path(sys.argv[1]))
    conferir()
