"""De/para simplificado (caminho "manter como está").

Lê a aba inventario_origem da controle_migracao.xlsx e acrescenta na aba de_para
uma linha por item que ainda não está lá: mesmo nome, decisão "migrar como está";
etapa de resultado (ganho/perdido) vira "transformar" para a situação.
Não apaga nem muda linha existente. Uso: python3 depara_simples.py <pasta do projeto>
"""
import sys
from pathlib import Path
from openpyxl import load_workbook

TIPOS = {"pipeline": "pipeline", "etapa": "etapa", "campo": "campo", "etiqueta": "tag",
         "motivo_perda": "motivo de perda", "usuario": "usuário", "carteira": "carteira"}
TIPO_ANTIGO = {"usuario": "responsável", "etiqueta": "tag", "motivo_perda": "motivo de perda"}

def linhas(ws):
    it = ws.iter_rows(values_only=True)
    cab = [str(c or "").strip() for c in next(it)]
    for r in it:
        if any(v not in (None, "") for v in r):
            yield dict(zip(cab, r))

def main(pasta):
    arq = Path(pasta) / "controle_migracao.xlsx"
    wb = load_workbook(arq)
    dp = wb["de_para"]
    cab = [str(c.value or "").strip() for c in dp[1]]
    ja = {(str(r.get("tipo_antigo") or ""), str(r.get("pipeline_antigo") or ""), str(r.get("objeto_antigo") or ""))
          for r in linhas(dp)}
    novas = 0
    for it in linhas(wb["inventario_origem"]):
        tipo = str(it.get("tipo") or "").strip()
        if tipo not in TIPOS:
            continue
        nome, pip = str(it.get("nome") or "").strip(), str(it.get("pipeline") or "").strip()
        tipo_antigo = TIPO_ANTIGO.get(tipo, tipo)
        if not nome or (tipo_antigo, pip, nome) in ja:
            continue
        linha = {"objeto_antigo": nome, "tipo_antigo": tipo_antigo, "pipeline_antigo": pip,
                 "volume": it.get("volume"), "decisao": "migrar como está", "tipo_novo": TIPOS[tipo],
                 "objeto_novo": f"{pip} › {nome}" if tipo == "etapa" else nome, "status_existencia": "proposto"}
        if tipo == "etapa" and str(it.get("tipo_etapa") or "") in ("ganho", "perdido"):
            linha.update(decisao="transformar", tipo_novo="situação da oportunidade",
                         objeto_novo=it["tipo_etapa"],
                         regra_transformacao="etapa de resultado vira a situação; entra na última etapa de trabalho")
        dp.append([linha.get(c) for c in cab])
        ja.add((tipo_antigo, pip, nome))
        novas += 1
    wb.save(arq)
    print(f"{novas} linhas novas na aba de_para")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
