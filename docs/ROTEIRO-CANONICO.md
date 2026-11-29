# Roteiro canônico e protocolo de recuperação — prioridade editorial

Fonte normativa: esclarecimento do autor em 29/11/2026. Esta orientação prevalece sobre versões recentes e propostas anteriores de storyboard quando conflitantes.

## Prólogo — ordem obrigatória dos acontecimentos
1. Ren encontra na web uma versão de um aplicativo/jogo Eldoria em uma página de aparência suspeita. Mostrar o contexto da descoberta e a decisão de baixar.
2. Ren baixa, instala/abre o jogo e percebe que não está funcionando corretamente. Não transformar esse defeito em uma regra didática anunciada de antemão; mostrar a falha e sua reação.
3. Ren sai do jogo, no mundo real, e tenta pedir ajuda à sua IA habitual.
4. A ajuda não está disponível porque a cota de uso da IA já foi esgotada. Mostrar a tentativa e a mensagem de limite, não apenas supor que o leitor entenderá.
5. Recuperar das versões anteriores o desenvolvimento subsequente, inclusive a relação causal com a volta ao jogo, Lyra e a criação de Kael. Não inventar diálogos, acontecimentos ou causas não confirmadas pelo material. Antes de Kael existir, Ren não aparece fisicamente dentro de Eldoria: perspectiva subjetiva. Lyra é fada; não a confundir com a IA externa de Ren.

## Auditoria antes de editar
- A V40 é base técnica somente. Há versões até V42 e variantes; nenhuma tem precedência estética/narrativa só por ser mais recente. O storyboard é uma hipótese, não ordem para recriar.
- Abrir `historico/catalogo.html`, `historico/inventario.json` e as versões de `historico/versoes/`. Inspecionar visualmente TODAS as imagens distintas (inclusive avulsas e rejeitadas). Não basta ler nomes, alt text, hashes ou descrições. Se a ferramenta não puder inspecionar imagem, declarar o bloqueio e preparar a comparação para avaliação humana; não afirmar que viu.
- Começar pelo prólogo e capítulo 1. Comparar cenas lado a lado, inclusive versões mais antigas e variantes, no contexto das cenas anterior e seguinte. Verificar se download, falha, saída e tentativa de IA estão representados em ordem e com transições compreensíveis sem legenda explicativa externa.
- Para cada cena dos 11 capítulos, documentar em `docs/auditoria-editorial.md`: função narrativa; arquivos candidatos e versão de origem; evidências visuais (quadros/balões); continuidade; erros de arte e de ensino; escolha recomendada e justificativa. Classificar manter / restaurar / reordenar / corrigir pontualmente / criar somente se nenhuma alternativa funciona. Não confundir diagramas e mapas com páginas narrativas.
- Critérios em ordem: fidelidade ao enredo e causalidade; continuidade de personagens e mundo; clareza da leitura e diálogos; correção de Python; qualidade estética. Um ganho estético não compensa perda de história. Usar a melhor combinação de pranchas, não uma versão única inteira.
- Entregar primeiro auditoria e montagem candidata do prólogo em branch separada, com comparação antes/depois, sem modificar a base. Solicitar aprovação editorial antes de promover essa montagem, de substituir imagens existentes ou de gerar novas pranchas. Guardar todas as imagens originais e as referências, sem exclusões. Mudanças posteriores devem ser pequenas e reversíveis.
- Só depois da auditoria histórica reavaliar P01–P37 e as intervenções P06–P10. Não avançar automaticamente no plano de geração antigo. Preservar leitor, códigos, exercícios, RPG, persistência e demais recursos.

## Limitações do acervo
O acervo reúne os arquivos encontrados na biblioteca: 53 HTML históricos (prévia inicial, V2–V42 com variantes; V13 não localizada), 67 imagens avulsas e 207 imagens únicas por hash de bytes. Não há arquivo nomeado V1; a prévia inicial está incluída. Imagens que nunca foram salvas podem estar ausentes. HTMLs históricos têm as imagens base64 substituídas por referências locais; as imagens foram extraídas sem recompressão. Os HTMLs históricos são material de consulta, não builds homologados; o inventário registra o hash do HTML original. As 48 imagens da base continuam em assets/manga.
