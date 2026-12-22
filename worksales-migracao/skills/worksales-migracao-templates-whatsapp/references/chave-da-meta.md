# Chave da Meta: como o cliente cria (v1.0)

Com a chave da Meta no plugin, o assistente lê todos os modelos de mensagem com ID, categoria, status e qualidade, e o próprio cliente copia os modelos **só entre contas do mesmo Meta Business**. Se a empresa dona do número muda (outro Meta Business), não há cópia: os modelos são recriados e passam por nova aprovação da Meta. É o caminho recomendado.

## Antes: mesmo Meta Business ou outro?

Leia a aba `canais` (`business_destino`, preenchido pela frente A).
- **Mesmo Meta Business (Cenário A ou B):** a chave é criada nele e recebe a conta de origem e a de destino.
- **Outro Meta Business (Cenário C):** a chave é criada **só no Meta Business de origem** e **só para ler**. Não tente atribuir a conta de destino: ela é de outra empresa. O destino é conferido pela lista de modelos da WorkSales depois da conexão.

## Quem faz

Quem administra o Meta Business da empresa: normalmente o **gestor de tráfego** ou o **gestor de automações**. Precisa ser administrador do Meta Business. Se o cliente não souber quem é, pergunte quem cria os anúncios no Facebook e no Instagram.

Se essa pessoa não está disponível: (a) outro administrador do mesmo Meta Business; (b) o dono do Meta Business; (c) o suporte do sistema antigo, que pode mandar a lista de modelos. Grave em `onde_parou.modelos_whatsapp` o `pendente_do_cliente` com quem faz e a data combinada, e siga sem chave enquanto isso (`ler-modelos-antigos.md`). Não trave a frente.

## Passo a passo (uma vez só, uns 10 minutos)

Explique antes: "A Meta só entrega os modelos por uma chave ligada a um app da empresa. O app é só um cadastro na Meta; não é publicado e não aparece para ninguém."

1. **Criar o app:** entrar em developers.facebook.com > Meus apps > Criar app. Escolher o caso de uso **WhatsApp** (ou "Conectar-se com clientes pelo WhatsApp") e ligar o app ao Meta Business da empresa. Se a pessoa ainda não tem conta de desenvolvedor, a Meta pede para ativar na hora, com o mesmo login do Facebook.
2. **Criar o usuário do sistema:** em business.facebook.com > Configurações do negócio > Usuários > Usuários do sistema > Adicionar. Nome: "Migração WorkSales". Função: **Admin**.
3. **Dar acesso:** no usuário criado, Atribuir ativos:
   - o app do passo 1, com controle total;
   - a conta de WhatsApp de **origem**, com controle total; e, **só se o destino é do mesmo Meta Business**, também a de **destino** (a que a WorkSales usa). Se houver "Contas de mensagens" além de "Contas do WhatsApp", atribua as duas.
4. **Gerar a chave:** no mesmo usuário, Gerar token. Escolher o app, validade de **60 dias** e marcar `whatsapp_business_management` e `business_management`. Copiar a chave que aparece.
5. **Colocar no plugin:** colar no campo **Chave da Meta** do plugin (`/plugin configure worksales-migracao@worksales`), do mesmo jeito que a chave do sistema antigo (`worksales-migracao-setup/references/origem-por-chave.md`). A chave só passa a valer numa **conversa nova** aberta depois: peça ao cliente para abrir uma conversa nova nesta pasta e mandar `/worksales-migracao:modelos-whatsapp`.

A chave **nunca** vai no chat nem em arquivo. Se o cliente colar no chat, siga a regra de chave exposta.

## Testar

Leia as empresas e contas (`meta_contas`). Veio a conta de origem: pronto. Erro de chave: gere de novo (passo 4). Erro de permissão na conta de origem: falta atribuir o app ou essa conta (passo 3), uma vez. Se a conta de destino não aparece e ela é de outro Meta Business, está certo: não volte ao passo 3; o destino é conferido pela lista de modelos da WorkSales. Se mesmo assim a leitura falhar, siga sem chave (`ler-modelos-antigos.md`).

## Depois da migração

Quando os modelos estiverem aprovados na WorkSales, oriente o cliente a apagar o usuário do sistema "Migração WorkSales" (ou revogar a chave). O app pode ficar ou ser removido.

## Sem chave

Se ninguém da empresa puder criar o app, leia os modelos pelo sistema antigo, pelo conector oficial da Meta (que também exige um app) ou pelo texto que o cliente copiar, e recrie como rascunho na WorkSales. A cópia automática da Meta só existe com chave.
