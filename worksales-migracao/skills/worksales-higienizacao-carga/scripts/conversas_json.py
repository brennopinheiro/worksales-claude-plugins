"""Gera as conversas no modelo de importação em JSON (05_conversas_parteNN.json).

Uso: python3 conversas_json.py <pasta do projeto> <atividades.csv> [contatos.json ...]
Lê as mensagens (tipo "mensagem") do atividades.csv exportado do sistema antigo
(colunas id, tipo, contato_id, conversa_id, data_hora, autor, direcao, texto),
troca o contato perdedor pelo sobrevivente com o mapa_merge.csv, deixa de fora
mensagem só de anexo (sem texto) e mensagem de contato que não está nos arquivos
de contatos (quando passados), e corta em partes de 19.000 mensagens ou 9,5 MB.
Imprime só contagens, nunca texto de mensagem nem dado de pessoa.
"""
import csv, collections, json, re, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

MODELO = Path(__file__).resolve().parent.parent / "assets" / "modelos-importacao" / "modelo-messages.json"
LIMITE_LINHAS, LIMITE_BYTES = 19000, int(9.5 * 1024 * 1024)
BRASILIA = timezone(timedelta(hours=-3))
ENVIADA = {"from_hub", "outbound", "out", "enviada", "sent"}
SO_ANEXO = re.compile(r"^\[[A-Z_]+\]$")


def data_hora(v):
    v = (v or "").strip()
    if not v:
        return ""
    d = datetime.fromisoformat(v.replace("Z", "+00:00"))
    if d.tzinfo is None:
        d = d.replace(tzinfo=BRASILIA)  # sem fuso: horário de Brasília
    return d.astimezone(BRASILIA).isoformat(timespec="seconds")


def ids_contatos(arqs):
    ids = set()
    for a in arqs:
        ids |= {r.get("external_id") for r in json.load(open(a, encoding="utf-8"))[1:]}
    return ids


def main(pasta, atividades, contatos):
    pasta = Path(pasta)
    merge = {}
    mapa = pasta / "2_importacao_worksales" / "conferencia" / "mapa_merge.csv"
    if mapa.exists():
        for r in csv.DictReader(open(mapa, encoding="utf-8-sig"), delimiter=";"):
            merge[r["external_id_perdedor"]] = r["external_id_sobrevivente"]
    validos = ids_contatos(contatos) if contatos else None
    conta, msgs = collections.Counter(), []
    with open(atividades, encoding="utf-8-sig", newline="") as f:
        amostra = f.read(4096); f.seek(0)
        for r in csv.DictReader(f, delimiter=";" if amostra.count(";") > amostra.count(",") else ","):
            if (r.get("tipo") or "") != "mensagem":
                continue
            texto = (r.get("texto") or "").strip()
            if not texto or SO_ANEXO.match(texto):
                conta["só anexo, fora"] += 1
                continue
            ctt = merge.get(r.get("contato_id") or "", r.get("contato_id") or "")
            if not ctt or (validos is not None and ctt not in validos):
                conta["sem contato nos arquivos de contatos, fora"] += 1
                continue
            if not r.get("conversa_id") or not r.get("data_hora"):
                conta["sem conversa ou sem data, fora"] += 1
                continue
            enviada = (r.get("direcao") or "").strip().lower() in ENVIADA
            msgs.append({"external_id": r["id"], "contact_external_id": ctt, "contact_phone": "",
                         "conversation_external_id": r["conversa_id"], "deal_external_id": "",
                         "body": texto, "direction": "outbound" if enviada else "inbound",
                         "sent_at": data_hora(r["data_hora"]),
                         "sender_name": (r.get("autor") or "") if enviada else ""})
    msgs.sort(key=lambda m: (m["conversation_external_id"], m["sent_at"]))
    instr = json.dumps(json.load(open(MODELO, encoding="utf-8"))[0], ensure_ascii=False)
    saida = pasta / "2_importacao_worksales"
    partes, atual, tam = [], [], len(instr) + 8
    for m in msgs:
        linha = json.dumps(m, ensure_ascii=False)
        if atual and (len(atual) >= LIMITE_LINHAS or tam + len(linha.encode()) + 2 > LIMITE_BYTES):
            partes.append(atual); atual, tam = [], len(instr) + 8
        atual.append(linha); tam += len(linha.encode()) + 2
    if atual:
        partes.append(atual)
    for n, p in enumerate(partes, 1):
        arq = saida / f"05_conversas_parte{n:02d}.json"
        arq.write_text("[\n" + ",\n".join([instr] + p) + "\n]\n", encoding="utf-8")
    print(f"ok: {len(msgs)} mensagens em {len(partes)} partes, {len({m['conversation_external_id'] for m in msgs})} conversas")
    for k, v in conta.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
