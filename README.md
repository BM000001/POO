# Código de um Novo Mundo — Eldoria

Pacote inicial para continuar o mangá educativo no Codex, a partir da V40.

## Abrir
Extraia o ZIP e mantenha a estrutura de pastas. Abra `index.html` ou rode `python -m http.server 8000` na raiz e acesse `http://localhost:8000`. O leitor possui imagens locais e não exige instalação de bibliotecas para abrir.

## Continuar no Codex
Abra esta pasta como projeto local no Codex, ou importe seus arquivos para um repositório GitHub privado (sugestão: `Eldoria`) e selecione-o no Codex. Use a missão em `docs/MISSAO-CODEX.md`. Não publique antes da aprovação.

Verificação estática inicial: `python tools/verificar.py`. Não substitui testes de navegador.

O storyboard está em `docs/storyboard-continuidade.html`; as referências de arte extraídas são `assets/manga/`. O inventário da base é `docs/inventario-v40.json`.

## Histórico editorial recuperado

- `docs/ROTEIRO-CANONICO.md`: prioridade editorial e critérios de recuperação.
- `historico/catalogo.html`: catálogo visual; abrir localmente.
- `historico/inventario.json`: rastreabilidade de cada imagem e versão.
- `historico/versoes/`: leitores históricos com imagens externas locais.
- A V40 permanece como base técnica; não iniciar novas gerações antes da auditoria.
