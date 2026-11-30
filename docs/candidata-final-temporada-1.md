# Primeira temporada de Eldoria — candidata final

Montagem narrativa aprovada em `d86705121edb84aa04401ae6da46fbe24338f127`. Edição congelada para leitura integral. A publicação no Pages é um HTML em `entregas/Eldoria-temporada-1.html`, separado do leitor V40. A branch editorial conserva o acervo e as fontes de reconstrução. A integração definitiva aguarda aprovação após a leitura.

A exportação remove avisos de produção da interface. Corrige o transbordamento horizontal de cartões e do mapa do RPG com largura de 320 px. A comparação confirmou que as 68 imagens incorporadas, sua ordem, o texto narrativo, as legendas, os exemplos e o JavaScript não mudaram.

## Validação

- Verificação estática do V40 e comparação da exportação com a candidata anterior.
- Chromium com rede desligada, 11 capítulos, seleção de capítulo, conclusão, ampliação por teclado, mais/menos e fechamento do diálogo.
- Correção dos 10 questionários, respostas incompletas, limpeza, feedback e campo de resposta escrita.
- 10 missões do RPG até o resgate, com erros previstos, teste dos cristais, uso de poção, tentativa de portal com registros inacessíveis e reinício isolado do RPG.
- Restauração de respostas, texto, progresso e RPG em nova instância com armazenamento simulado. A persistência nativa em Safari e a abertura em um iPhone real ainda não foram testadas.
- Larguras de 320, 390, 768 e 1280 px sem transbordamento horizontal. Nenhuma requisição HTTP externa durante o teste offline.

## Leitura e reconstrução

[Prévia final no GitHub Pages](https://bm000001.github.io/POO/entregas/Eldoria-temporada-1.html)

Para reconstruir, execute `python tools/montar_edicao_candidata.py DIRETÓRIO` com `lxml` e Pillow. A saída `Eldoria-manga-candidato.html` é autônoma.
