"""Confere um arquivo JSON de importação (contatos, oportunidades ou conversas) antes da subida.
Uso: python3 conferir_json.py ARQUIVO.json [CONTATOS.json ...]
Confere contra a lista do primeiro objeto (_instrucoes): pipelines, etapas e campos que existem na conta.
Passe os arquivos de contatos junto com os de oportunidades e conversas para conferir contact_external_id.
Imprime só contagens e códigos, nunca nome, telefone ou e-mail."""
import collections, json, re, sys

DATA = re.compile(r'^\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2})?([+-]\d{2}:?\d{2}|Z)?)?$')
LIMITE_LINHAS, LIMITE_BYTES = 19000, int(9.5 * 1024 * 1024)


def ler(arq):
    with open(arq, encoding='utf-8') as f:
        d = json.load(f)
    if not isinstance(d, list) or not d or '_instrucoes' not in d[0]:
        sys.exit(f'{arq}: precisa ser uma lista cujo primeiro objeto é o _instrucoes do modelo')
    return d[0]['_instrucoes'], d[1:]


def tipo(inst, regs):
    r = regs[0] if regs else inst
    if 'conversation_external_id' in r:
        return 'conversas'
    return 'oportunidades' if ('source_pipeline' in r if regs else 'pipelines' in inst) else 'contatos'


def conferir(arq, contatos_ids):
    import os
    inst, regs = ler(arq)
    erros, avisos = collections.Counter(), collections.Counter()
    exemplos = collections.defaultdict(list)

    def erro(tipo, reg):
        erros[tipo] += 1
        if len(exemplos[tipo]) < 5:
            exemplos[tipo].append(reg.get('external_id', '?'))
    t = tipo(inst, regs)
    deals = t == 'oportunidades'
    conversa = collections.defaultdict(set)
    campos = {c['nome']: c.get('de', 'contato') for c in inst.get('campos_existentes', [])}
    etapas = {p['pipeline']: set(p['stages']) for p in inst.get('pipelines', [])}
    ids = collections.Counter(r.get('external_id') for r in regs)
    for r in regs:
        if not r.get('external_id'):
            erro('sem external_id', r)
        elif ids[r['external_id']] > 1:
            erro('external_id repetido no arquivo', r)
        for n in r.get('internal_note') or []:
            if not str(n.get('texto', '')).strip():
                erro('nota sem texto', r)
            if n.get('data_criacao') and not DATA.match(n['data_criacao']):
                erro('data da nota fora do formato', r)
        for k in ('created_at', 'closed_at'):
            if r.get(k) and not DATA.match(r[k]):
                erro(f'{k} fora do formato', r)
        for nome in (r.get('campos_personalizados') or {}):
            if campos and nome not in campos:
                erro(f'campo que não existe na conta: {nome}', r)
        if t == 'conversas':
            if not r.get('conversation_external_id'):
                erro('mensagem sem conversation_external_id', r)
            if not str(r.get('body', '')).strip():
                erro('mensagem sem texto (body)', r)
            if r.get('direction') not in ('inbound', 'outbound'):
                erro('direction diferente de inbound ou outbound', r)
            if not r.get('sent_at') or not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?([+-]\d{2}:?\d{2}|Z)$', str(r['sent_at'])):
                erro('sent_at sem data, hora e fuso', r)
            if not r.get('contact_external_id') and not r.get('contact_phone'):
                erro('mensagem sem contato', r)
            elif contatos_ids and r.get('contact_external_id') and r['contact_external_id'] not in contatos_ids:
                erro('contato que não está nos arquivos de contatos', r)
            if r.get('contact_phone') and not re.match(r'^\+\d{8,15}$', r['contact_phone']):
                erro('contact_phone fora do E.164', r)
            conversa[r.get('conversation_external_id')].add(r.get('contact_external_id') or r.get('contact_phone'))
        elif deals:
            if r.get('source_stage') not in etapas.get(r.get('source_pipeline'), ()):
                erro(f"etapa que não existe: {r.get('source_pipeline')} › {r.get('source_stage')}", r)
            if r.get('status') not in ('open', 'won', 'lost'):
                erro('status diferente de open, won ou lost', r)
            if not r.get('contact_external_id') and not r.get('contact_phone'):
                erro('oportunidade sem contato', r)
            elif contatos_ids and r.get('contact_external_id') and r['contact_external_id'] not in contatos_ids:
                erro('contato que não está nos arquivos de contatos', r)
            if r.get('amount') and not re.match(r'^\d+(\.\d{1,2})?$', str(r['amount'])):
                erro('amount fora do formato 1500.00', r)
        else:
            if not str(r.get('full_name', '')).strip():
                erro('contato sem nome (full_name é obrigatório)', r)
            if not r.get('phone_e164') and not r.get('email'):
                avisos['contato sem telefone e sem e-mail'] += 1
            if r.get('phone_e164') and not re.match(r'^\+\d{8,15}$', r['phone_e164']):
                erro('telefone fora do E.164', r)
            if r.get('opt_out') not in (None, '', 0, 1, '0', '1'):
                erro('opt_out diferente de 0 ou 1', r)
    if t == 'conversas' and any(len(v) > 1 for v in conversa.values()):
        avisos['conversa com mais de um contato'] += sum(len(v) > 1 for v in conversa.values())
    tam = os.path.getsize(arq)
    if len(regs) > LIMITE_LINHAS or tam > LIMITE_BYTES:
        avisos[f'arquivo acima de 19.000 registros ou 9,5 MB ({len(regs)} registros, {tam / 1e6:.1f} MB)'] += 1
    print(f"\n{arq}: {len(regs)} {'mensagens' if t == 'conversas' else t}, {tam / 1e6:.1f} MB")
    for k, v in erros.items():
        print(f'  ERRO {k}: {v} (ex.: {", ".join(map(str, exemplos[k]))})')
    for k, v in avisos.items():
        print(f'  aviso {k}: {v}')
    if not erros:
        print('  ok, nenhum erro')
    return not erros


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    contatos = set()
    for a in sys.argv[1:]:
        inst, regs = ler(a)
        if tipo(inst, regs) == 'contatos':
            contatos |= {r.get('external_id') for r in regs}
    ok = all([conferir(a, contatos) for a in sys.argv[1:]])
    sys.exit(0 if ok else 1)
