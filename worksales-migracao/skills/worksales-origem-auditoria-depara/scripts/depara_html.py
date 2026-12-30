"""De/para em HTML: o cliente decide no navegador e o assistente grava na planilha.

  python3 depara_html.py gerar <pasta do projeto>
      Lê as abas de_para e pipelines da controle_migracao.xlsx e grava
      3_documentos/raio_x/de_para.html (abre no navegador, sem internet).
  python3 depara_html.py gravar <pasta do projeto> [arquivo]
      Lê o depara_decisoes.json salvo pela página (o arquivo indicado, ou
      3_documentos/raio_x/depara_decisoes.json, ou o mais recente em Downloads)
      e grava decisao, objeto_novo e regra_transformacao na aba de_para e o
      produto de cada pipeline na aba pipelines. Só muda o que o cliente mudou.
Só estrutura: nenhum dado de contatos entra na página.
"""
import hashlib, json, sys
from datetime import datetime
from pathlib import Path
from openpyxl import load_workbook

AQUI = Path(__file__).resolve().parent
MODELO = AQUI.parent / "assets" / "de_para.html"
DECISOES = ["migrar como está", "transformar", "juntar com", "arquivar", "descartar"]
EDITAVEIS = ("decisao", "objeto_novo", "regra_transformacao")


def texto(v):
    return "" if v is None else str(v).strip()


def cabecalho(ws):
    return [texto(c.value) for c in ws[1]]


def chave(r):
    return "|".join(texto(r.get(k)) for k in ("tipo_antigo", "pipeline_antigo", "objeto_antigo"))


def ler(ws):
    cab = cabecalho(ws)
    for n, r in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
        if any(v not in (None, "") for v in r):
            yield n, dict(zip(cab, r))


def gerar(pasta):
    arq = pasta / "controle_migracao.xlsx"
    wb = load_workbook(arq, read_only=True)
    linhas = [{"chave": chave(r), **{k: texto(r.get(k)) for k in ("objeto_antigo", "tipo_antigo", "pipeline_antigo", *EDITAVEIS)},
               "volume": r.get("volume") if r.get("volume") is not None else ""} for _, r in ler(wb["de_para"])]
    produto = {}
    for _, r in ler(wb["pipelines"]):
        nome = texto(r.get("pipeline"))
        if nome:
            produto.setdefault(nome, texto(r.get("produto")))
    if not produto:  # aba pipelines vazia: os pipelines do de/para
        for l in linhas:
            if l["tipo_antigo"] == "pipeline" and l["objeto_novo"]:
                produto.setdefault(l["objeto_novo"], "")
    vistas = {}
    for l in linhas:
        vistas[l["chave"]] = vistas.get(l["chave"], 0) + 1
    repetidas = [k for k, n in vistas.items() if n > 1]
    dados = {"empresa": pasta.name, "sistema": "Sistema antigo", "data": datetime.now().strftime("%d/%m/%Y"),
             "decisoes": DECISOES, "linhas": linhas,
             "pipelines": [{"pipeline": p, "produto": v} for p, v in produto.items()],
             "produtos_sugeridos": sorted({v for v in produto.values() if v})}
    dados["id"] = hashlib.sha1(json.dumps([l["chave"] for l in linhas] + list(produto), ensure_ascii=False).encode()).hexdigest()[:12]
    html = MODELO.read_text(encoding="utf-8")
    ini = html.index('<script id="dados" type="application/json">') + len('<script id="dados" type="application/json">')
    fim = html.index("</script>", ini)
    corpo = json.dumps(dados, ensure_ascii=False).replace("</", "<\\/")
    saida = pasta / "3_documentos" / "raio_x" / "de_para.html"
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_text(html[:ini] + "\n" + corpo + "\n    " + html[fim:], encoding="utf-8")
    print(f"ok: {saida} com {len(linhas)} itens e {len(produto)} pipelines")
    if repetidas:
        print(f"aviso: {len(repetidas)} itens repetidos (mesmo tipo, pipeline e nome); a página mostra os dois, mas a gravação usa o primeiro")


def achar(pasta, indicado):
    if indicado:
        return Path(indicado).expanduser()
    local = pasta / "3_documentos" / "raio_x" / "depara_decisoes.json"
    if local.exists():
        return local
    baixados = sorted((Path.home() / "Downloads").glob("depara_decisoes*.json"), key=lambda f: f.stat().st_mtime, reverse=True)
    if baixados:
        return baixados[0]
    sys.exit("Não achei o depara_decisoes.json: peça ao cliente para clicar em Salvar decisões e dizer onde o arquivo ficou.")


def gravar(pasta, indicado=None):
    arq_dec = achar(pasta, indicado)
    dec = json.loads(arq_dec.read_text(encoding="utf-8"))
    if dec.get("formato") != "worksales-depara-decisoes":
        sys.exit(f"{arq_dec} não é um arquivo salvo pela página do de/para.")
    arq = pasta / "controle_migracao.xlsx"
    wb = load_workbook(arq)
    dp = wb["de_para"]
    cab = cabecalho(dp)
    posicao = {}
    for n, r in ler(dp):
        posicao.setdefault(chave(r), n)
    mudadas, sem_linha, invalidas = 0, [], []
    for l in dec.get("linhas", []):
        n = posicao.get(l.get("chave"))
        if not n:
            sem_linha.append(l.get("chave"))
            continue
        if l.get("decisao") and l["decisao"] not in DECISOES:
            invalidas.append(l["chave"])
            continue
        mudou = False
        for k in EDITAVEIS:
            if k in cab and texto(dp.cell(n, cab.index(k) + 1).value) != texto(l.get(k)):
                dp.cell(n, cab.index(k) + 1).value = texto(l.get(k)) or None
                mudou = True
        mudadas += mudou
    pp = wb["pipelines"]
    cabp = cabecalho(pp)
    produtos, sem_pipeline = 0, []
    if "produto" not in cabp:
        sys.exit("A aba pipelines não tem a coluna produto: gere a planilha com a versão nova do plugin.")
    for p in dec.get("produtos", []):
        alvo = [n for n, r in ler(pp) if texto(r.get("pipeline")) == texto(p.get("pipeline"))]
        if not alvo:
            if texto(p.get("produto")):
                sem_pipeline.append(texto(p.get("pipeline")))
            continue
        for n in alvo:
            c = pp.cell(n, cabp.index("produto") + 1)
            if texto(c.value) != texto(p.get("produto")):
                c.value = texto(p.get("produto")) or None
                produtos += 1
    wb.save(arq)
    print(f"ok: {mudadas} linhas do de/para e {produtos} linhas de produto gravadas, de {arq_dec}")
    if sem_linha:
        print(f"aviso: {len(sem_linha)} itens da página não estão mais na aba de_para (não gravados)")
    if invalidas:
        print(f"aviso: {len(invalidas)} decisões fora da lista (não gravadas)")
    if sem_pipeline:
        print("aviso: produto sem linha na aba pipelines: " + "; ".join(sem_pipeline))


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("gerar", "gravar"):
        sys.exit(__doc__)
    pasta = Path(sys.argv[2]).expanduser().resolve()
    gerar(pasta) if sys.argv[1] == "gerar" else gravar(pasta, sys.argv[3] if len(sys.argv) > 3 else None)
