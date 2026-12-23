# Notas do projeto — materiais de suporte webPosto

## Conteúdo do repositório

- `prompts/assistente-suporte.md`: prompt do assistente de IA do sistema de suporte. A base de
  conhecimento oficial fica em https://conhecimento.click/knowledge-base (mantida pelo usuário).
- `guia/manual-perguntas-respostas-webposto.pdf`: Manual de Perguntas e Respostas (~3.100 perguntas, ~608 páginas),
  gerado por `scripts/manual_qa_pdf.py` a partir das páginas do espaço webPosto baixadas da API do Confluence
  (pedido explícito do usuário em 23/12/2026). O mesmo script gera também `guia/manual-por-modulo/NN-modulo.pdf`
  (um PDF por módulo; módulos com menos de 40 perguntas vão juntos em "Outros módulos") e o zip `guia/manual-por-modulo.zip`.
- `base-ia/`: as mesmas perguntas em texto puro (JSON, CSV com `;` e Markdown), completo e por módulo, para importar
  em bases de conhecimento de IA (IntelliCall). Gerado com `scripts/manual_qa_pdf.py PASTA --texto`. O repositório é
  público, então os arquivos têm link raw.githubusercontent.com.
- Importação no MongoDB do IntelliCall: `scripts/kb_grupos.py` gera `base-ia/importacao-mongo.json` (31 bases, ~3.000 perguntas, por
  módulo/assunto) e `importacao-mongo-unica.json` (1 base com tudo, ~410 mil tokens) e `importacao-mongo-pacotes.json` (6 pacotes por área, respostas compactas em ~90 palavras, 30–65 mil tokens cada; o agente do IntelliCall aceita só UMA base), e `scripts/importar_kb_mongo.js` (mongosh) grava copiando a estrutura de uma base "MODELO" criada no
  painel. Esquema real conferido em 23/12/2026 (coleção knowledgebases: name, description, basicInfo,
  faqs[{question, answer, _id}], otherInfo, createdBy). Backup do usuário: /root/backup-antes-kb na VPS clickvirtual.
  23/12/2026: os 6 pacotes foram gravados (bases antigas apagadas). Para salvar bases grandes no painel, o limite do
  Express foi aumentado para 10mb em /root/intellicall/backend/server.js (backup server.js.bak); uma atualização do
  IntelliCall pode desfazer isso.
- `guia/guia-autoajuda-webposto.pdf`: Guia Rápido de Autoajuda (11 páginas), gerado por `scripts/guia_pdf.py`
  (reportlab). O texto do guia está no próprio script.

## Decisões

- 15/11/2026: o usuário pediu para **excluir por completo** o site estático gerado a partir do Confluence
  (gerador, `_site/`, scripts de vídeos). Não recrie esse site nem republique conteúdo do Confluence
  sem um pedido explícito.
- O assistente de suporte não deve inventar endereços: só https://conhecimento.click/knowledge-base
  ou links exatos vindos da base de conhecimento.
