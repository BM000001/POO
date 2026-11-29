# Eldoria — instruções permanentes para agentes

## Objetivo
Continuar **Código de um Novo Mundo — Eldoria**, mangá educativo em português brasileiro, temporada 01, do prólogo ao capítulo 10. A história deve ensinar programação Python e POO organicamente por meio da aventura. Não substituir o projeto existente por um novo.

## Prioridade obrigatória: recuperação narrativa
Leia primeiro `docs/ROTEIRO-CANONICO.md`. O esclarecimento do autor prevalece sobre qualquer versão ou storyboard. Antes de implementar intervenções, audite todo o acervo histórico visualmente e apresente a montagem candidata do prólogo. Não avance automaticamente em P06–P10, não gere novas imagens e não substitua as existentes antes de aprovar a recuperação editorial.

## Fonte de verdade
- `index.html`: leitor V40 importado (base técnica, não autoridade narrativa); a única alteração inicial é a extração de 48 imagens embutidas para `assets/manga/`, sem recompressão.
- `docs/storyboard-continuidade.html`: plano editorial baseado na V38. As posições são históricas; reconciliar com a V40 antes de aplicar.
- `docs/inventario-v40.json`: inventário verificável da base.
- `docs/CHECKPOINT.md`: estado inicial e próximas prioridades.

## Regras
1. Prioridade atual: continuidade narrativa e visual, não redesign ou novos sistemas. Ler cenas consecutivas como um leitor; mostrar ações, reações, passagem de tempo, causa e consequência. Não trocar imagens boas apenas por estética.
2. Preservar roteiro, diálogos, 11 seções de capítulos, exercícios, códigos, RPG, progresso/localStorage, recursos offline e navegação. Não usar dados de exemplo como substitutos.
3. Ren está fisicamente no quarto no mundo real; em Eldoria antes de criar Kael, a câmera é subjetiva e Ren não tem corpo. Manter a distinção Ren/Kael, personagens (Lyra, Kael, Brom, Null, Darius), roupas, armas, cenários e estilo mangá predominantemente preto e branco conforme referências.
4. Pranchas devem ter leitura clara em celular, balões legíveis em PT-BR, continuidade de personagem e ações. Diagramas e caixas didáticas complementam, não substituem pranchas narrativas. Não apresentar arte placeholder como final.
5. Trabalhar em lotes de até cinco intervenções. Se não houver ferramenta de geração de imagens, preparar briefs detalhados e registrar pendências; não fingir que imagens foram geradas. Manter arquivos originais e IDs estáveis.
6. Validar os exemplos de Python quando executáveis; revisar explicações, questões e gabaritos; não simplificar incorretamente POO.
7. Antes de concluir cada lote, testar navegação, mídia, RPG, persistência e viewport móvel; distinguir WebKit emulado de Safari em iPhone físico. Preservar funcionamento offline e não introduzir serviços pagos ou dependências remotas sem autorização.
8. Git: repositório independente e privado inicialmente; commits pequenos, checkpoint por lote, sem publicar ou fazer merge automático.
9. Não criar uma nova versão HTML gigante a cada alteração; editar arquivos fonte e versionar por Git. Manter opção de exportar leitor HTML autônomo para leitura offline.
