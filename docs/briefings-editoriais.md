# Briefings para lacunas de Eldoria

A [edição candidata](relatorio-edicao-candidata.md) tem solução de leitura para todas as cenas abaixo. A geração fica sujeita à aprovação do autor. Os briefings se aplicam apenas se a edição final precisar de arte contínua além da montagem atual.

| Lacuna de arte | Posição | Solução atual | Necessidade de nova arte |
| --- | --- | --- | --- |
| O gesto de reabrir o jogo | Prólogo, após a cota e antes da nova conexão | Reação → Ren recoloca o visor → reconexão | Apenas se for necessário mostrar o clique ou usar um take exclusivo da segunda abertura. |
| O golpe de 25 a 5 HP | Capítulo 3, entre 055 e 056 | Console de leitura com o comando e 5 HP | Apenas para uma edição toda desenhada. |
| A última linha do traceback | Capítulo 7, entre 094 e 095 | Traceback em HTML do leitor | Apenas para incorporar o diagnóstico à arte. |
| O combate do guardião | Capítulo 9, entre 105 e 103 | Dois golpes e estado da espada na prosa e no console | Necessário se a luta tiver de ser acompanhada em quadros. |
| Verificação dos três registros | Capítulo 10, entre 115 e 108 | Validação já explicada na prosa e no código | Apenas para mostrar o resultado visualmente. |

## Prólogo — o gesto de reabrir Eldoria

**Função.** Ligar a cota esgotada à decisão de tentar a recuperação anunciada pelo jogo. A montagem já mostra a saída pelo gesto de tirar o visor e a decisão de voltar pelo gesto de recolocá-lo. O acionamento da janela do jogo é a lacuna específica, caso o corte não seja aprovado.

**Contexto.** Inserir entre a reação ao limite em 016 e o menu de 014. As aberturas de 001, 011, 018, 138, 167 e 189 mostram a primeira entrada. A faixa de 012 pede à IA chamada Lyra que faça a conexão, e 201 oferece a conexão pela IA externa. Essas ações mudam quem decide voltar. A edição usa “Eu fico sem jogar?” de 016, o quadro do visor de 167 e o painel inicial de 189. O corte conserva a iniciativa de Ren.

**Quadros.**

1. No quarto de Ren, o aviso de cota continua no monitor. Mostrar o visor e a decisão de voltar à janela de Eldoria. O enquadramento pode privilegiar o olhar ou o cursor. A escolha deve ser legível sem um balão explicativo.
2. Close do jogo reabrindo e da mensagem de conexão. Retomar a interface estabelecida em 001 ou 189. Uma vez dentro de Eldoria, manter o ponto de vista subjetivo.
3. Se a montagem precisar de uma ponte adicional, mostrar o diagnóstico oferecendo acesso ao ambiente de recuperação, com a interface equivalente à de 004. Cortar para o cursor já existente em 014 e, em seguida, para a fada em 015.

Usar a iluminação do quarto da abertura, o visor de 011 e o Ren de 016. Preservar a ordem falha, saída, pedido, limite, retorno e suporte. A origem da edição suspeita permanece desconhecida. A assistente externa aparece como tela, e Lyra entra depois como fada. Nenhuma fala nova é necessária. Se for solicitado um comando de interface específico, sua redação precisa passar pelo autor. A aceitação editorial é ler a decisão de Ren ao passar os quadros, sem depender de legenda externa.

## Capítulo 3 — golpe intermediário

**Função e posição.** Após o primeiro golpe de 055, representar a segunda chamada de ataque antes de “Mais um golpe!” em 056. Ela explica por que o próximo golpe sem limite produz −15. 053, 055, 143 e 188 mostram o primeiro golpe e os 25 HP. 052 e 056 mostram o resultado negativo. 051 ilustra o reteste já corrigido e, por isso, o HUD de 5 HP nessa página não pertence à tentativa defeituosa.

**Quadro, se necessário.** No mercado, mostrar Kael seguindo o golpe, com Lyra atrás dele e o javali ainda em pé. Preservar capa, armadura, cenário e escala de 055 e 056. Enquadrar o efeito no javali e destacar o console com o segundo `kael.atacar(javali)` e a vida restante 5. A expressão de Ren ainda deve ser concentrada. Manter a surpresa para o resultado −15 em 056. Nenhum balão adicional é necessário.

## Capítulo 7 — traceback legível para a falha da poção

**Função.** Fazer o leitor enxergar a linha que Lyra pede a Ren para ler. Em 094, o terminal está desfocado. A alternativa 161 mostra outro erro, em `NoneType.curar`, incompatível com a causa deste capítulo. O traceback em HTML já resolve a leitura.

**Quadro, se decidido incorporar a informação ao mangá.** Entre o apontar de Lyra em 094 e a cura de 095, usar um inserto do terminal no mesmo cenário de floresta. Mostrar a operação da poção que acessa `alvo.vida_maxima` e a linha final `AttributeError: 'Personagem' object has no attribute 'vida_maxima'`. Copiar os detalhes do exemplo já conferido no leitor. Reservar o destaque à última linha e manter a cura e o mapa nos quadros existentes. Compor o terminal em texto legível na largura de um telefone.

## Capítulo 9 — dois golpes contra o guardião

**Função e posição.** Entre o despertar em 105 e a queda em 103, mostrar que o equipamento e o método corrigido resolvem o obstáculo. 104/107 são um retrato conceitual de outro desenho do guardião. 106 repete o despertar. A cena de combate em 129 acrescenta figuras ao trio, e 137 apresenta outro inimigo. Nenhuma dessas alternativas registra os dois golpes com a vida e a durabilidade coerentes.

**Quadros, se aprovada uma versão toda desenhada.**

1. Na masmorra de 105, Kael enfrenta o mesmo guardião de pedra com símbolo no peito. Darius e a fada Lyra ficam em segundo plano. Kael executa o primeiro golpe com a espada de Brom. Mostrar 55 → 20 HP e uma utilização restante da espada.
2. Kael completa o segundo golpe com a mesma lâmina. Mostrar 20 → 0 HP e zero utilizações restantes. O efeito deve resultar do combate já explicado. Preservar a direção do movimento e o corredor que 103 vai revelar.
3. Cortar para o guardião caído de 103. A cela e a voz já estão recuperadas e ficam intactas. Se incluir a pausa da poção, usar quadro separado ou o console existente: 75 → 100 HP, com cura efetiva 25. A tentativa de reutilizar aquele frasco é rejeitada.

Priorizar o esforço de Kael, a escala do guardião e a leitura dos dois estados. Não é necessário acrescentar falas ou personagens. Os números devem seguir os exemplos do leitor.

## Capítulo 10 — verificação dos registros antes de abrir o portal

**Função.** Mostrar a passagem dos três registros bloqueados para três registros válidos, antes do reencontro. 109 mostra o estado anterior e 108 mostra a consequência. A prosa do leitor já descreve a verificação. Os painéis de 173, 187 e 197 mostram recuperação genérica ou regras diferentes.

**Quadro, se decidido ilustrar a verificação.** Inserir entre 115 e 108. Repetir a moldura e os três retratos do painel de 109. Fazer o resultado distinguir claramente um teste que rejeita registro ausente de uma verificação final bem-sucedida dos registros existentes de Luna, Mira e Theo. Usar os nomes e a condição já presentes no leitor. A abertura continua em 108. Não acrescentar um confronto físico nem apresentar a restauração de Eldoria como total. A candidata retira a notificação de renovação atribuída à fada. Ela ainda oferece ajuda dentro de Eldoria. No epílogo, o diálogo de Ren é dirigido à IA habitual conforme a prosa candidata, sem mostrar a tela em que a arte antiga desenhava a fada.

## Decisão de produção desta candidata

O [relatório de conferência](relatorio-edicao-candidata.md) registra as alternativas comparadas. O aviso do prólogo, o traceback e a verificação do portal foram resolvidos com letreiramento. O golpe de 25 a 5 HP reaproveita a faixa de impacto de 051. Apenas o combate do guardião recebeu arte nova, com dois quadros baseados no despertar de 105 e na queda de 103. Os demais briefings ficam como referência editorial.
