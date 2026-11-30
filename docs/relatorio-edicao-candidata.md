# Eldoria — relatório da edição candidata

A edição usa o leitor V40 como base técnica e a auditoria do commit `9ec39e4` como base editorial. A montagem de todos os capítulos está em um HTML autônomo. O comparativo reúne as mudanças visuais por cena com a V40. O arquivo [prologo-candidato.html](prologo-candidato.html) conserva a comparação com as famílias históricas da abertura. A [auditoria aprovada](auditoria-editorial.md) e o [índice do acervo](indice-auditoria-editorial.md) dão acesso à proveniência e aos originais.

## Alterações e passagens entre capítulos na candidata anterior

| Capítulo | Alterações na candidata | Continuidade e limite |
| --- | --- | --- |
| Prólogo · O barato saiu caro | Recuperados em 155 o anúncio oficial e a página com a caveira. Mantidos download, instalação e falha. A visão inicial de Eldoria é subjetiva. Sai pelo gesto do visor em 113 e pede ajuda à IA em 201. A cota e a reação vêm de 016. Depois de “Eu fico sem jogar?”, Ren decide agir e recoloca o visor em 167, seguido da reconexão em 189. O diagnóstico de 004 anuncia a recuperação, 014 mostra a interface e a escolha do suporte, e 015 introduz a fada. | Causa e sequência ficam nas pranchas. A origem da versão suspeita permanece em aberto. A mensagem confirma que a cota de **execução** acabou e explicita que a conversa ainda está disponível, como nos originais 016 e 164. O plano de reentrada usa o gesto de uma versão da primeira abertura. |
| 1 · Um herói que não existe | 166 substitui a página que terminava em `pass`. A chamada `kael = Personagem()` fica visível antes de 032. A expressão “não é uma cópia” é qualificada na prosa: `is` distingue identidades, sem comparar atributos. | O corpo, as mãos e o reflexo só surgem depois da instanciação. A falta de `vida` e o vulto fragmentado permanecem. O problema de identidade reaparece no portão. |
| 2 · Quem sou eu? | Abertura liga o avatar materializado ao registro ausente. Mantidos o guarda, a explicação de `__init__`, o teste 100 → 90 sem mexer nos 150 de Darius, e a confirmação no portão. | A atribuição manual é relatada pelo próprio Ren e prepara a automatização com `__init__`. A entrada na cidade fica no final, sem incluir o rugido de 038/195, que duplicaria a abertura do combate. |
| 3 · O primeiro combate | Inserido o segundo golpe no console de leitura, com a saída 5 HP, entre 055 e 056. Assim, a terceira subtração sem limite explica −15. São mantidos a correção de 054 e o prêmio de 049. A prancha 051 mostra o reteste de 5 a 0. | O código mantém **dano efetivo** distinto de **vida restante**. O reteste é separado dos golpes com defeito. A comerciante e a recompensa conduzem à ferraria. |
| 4 · Além dos portões | As cinco pranchas da V40 funcionam juntas. Preservadas a recompensa, a ferraria, a abstração e a espada que cai. | O aço de 062 é exemplo conceitual de atributos e não fixa os valores da espada de Brom. O acesso a `vida_maxima` no código da poção prepara o problema do módulo antigo no capítulo 7. O cinto vazio prepara o capítulo 5. |
| 5 · A espada de Brom | Recuperadas 078, 081, 082 e 083. As páginas mostram associação, teste com `is`, desgaste observável pela outra referência, duas espadas do mesmo conteúdo, cinto vazio, mochila e carta. | `None` representa o equipamento ausente; a mochila e a carta motivam a ida à guilda. A prosa distingue empréstimo na história de teste com duas referências. `==` continua explicado no contexto daquela classe. |
| 6 · A guilda dos aventureiros | Mantidos convite, mochila compartilhada e o desfecho de Darius. Recuperados os três quadros didáticos de 090. O quadro superior foi omitido porque o balão de registro parece apontar para o próprio Darius. | O primeiro quadro com a carta mantém os três desaparecidos. O quarto nome intermitente continua como pista na prosa. A troca de lista é por instância, e a espada segue com Kael. |
| 7 · Algo está errado | Mantidos os quadros do erro e o traceback legível de V40. Recuperada 095 para cura, mapa e assinatura de Null. A variante 161 foi descartada para esta cena porque trocava `vida_maxima` ausente por `NoneType.curar` e mudava a quantidade curada. | Kael recupera 20 pontos e termina com 100 HP. A cura e o surgimento de Null têm causas distintas. O mapa encontrado conduz à torre. |
| 8 · O colapso de Eldoria | Recuperada 101 entre a falha de ativação e o reparo. O leitor vê `100 / -1 = -100.0` antes da correção. As instruções de exceções e as pranchas da torre e do quinto cristal ficam. | O editor trata falha e valida regra. Darius aciona fisicamente os cinco cristais. A assinatura da floresta aponta a entrada da masmorra. |
| 9 · A masmorra esquecida | Mantido 105, que já mostra os nomes e o guardião. Restaurado 103, do guardião derrotado à voz na passagem. A luta continua na prosa V40, pois 129 inclui combatentes extras e 104/107 mudam a aparência do guardião sem mostrar a luta. | Com os golpes, o guardião passa de 55 para 20 e depois a 0. Nesta luta Kael tem 75 HP e usa **outra** poção: capacidade 50, cura efetiva 25. O segundo uso do **mesmo** frasco falha. A cena não implica que o frasco do capítulo 7 possa ser reutilizado. |
| 10 · Null | Restaurados 110, 109 e 115 antes de 108. Removida a frase que atribuía a renovação da cota a Lyra. No epílogo, 113 conserva o amanhecer, o visor e a fala final de Ren. O trecho da tela com a aparência da fada foi omitido. | 110 responde à voz da passagem; a recuperação usa os registros existentes. Null desaparece e ainda faltam arquivos. A mesma IA habitual volta a ser mencionada no quarto, onde Ren pede orientação. A fada continua no mundo de Eldoria. |

## Avaliação da candidata anterior

Escala de 0 a 10. As notas se referem à candidata, incluindo suas passagens em prosa. A avaliação de arte considera composição, expressão e consistência dentro do capítulo, com preferência pela imagem que melhor cumpre sua função.

| Capítulo | Coerência narrativa | Continuidade visual | Fidelidade ao roteiro | Clareza dos diálogos | Consistência dos personagens | Ritmo | Qualidade artística | Evidência para as notas |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Prólogo | 9 | 8 | 9 | 9 | 9 | 8 | 8 | Corte de reação, visor e reconexão esclarece a volta. Os recortes mudam proporções e a tela preservada distingue execução de conversa. |
| 1 | 9 | 9 | 9 | 8 | 9 | 8 | 9 | Instanciação e reflexo têm causa clara. Parte da explicação de identidade ainda alterna prancha e código. |
| 2 | 9 | 9 | 9 | 8 | 9 | 8 | 9 | Pedido do guarda e confirmação se respondem. A atribuição manual acontece entre quadros; o diagrama de classe é denso. |
| 3 | 9 | 8 | 9 | 8 | 9 | 8 | 8 | O cálculo agora fecha. O console intermediário é tipográfico e a confirmação de 051 muda moldura, asas e HUD. |
| 4 | 9 | 9 | 9 | 9 | 9 | 8 | 9 | Bancada, objetos e cinto têm continuidade. A dupla página de definições desacelera a ação na ferraria. |
| 5 | 9 | 8 | 9 | 9 | 9 | 8 | 8 | Marca na lâmina e cinto vazio sustentam a lição. As páginas antigas têm resolução menor e cabeçalhos que retomam o capítulo. |
| 6 | 8 | 8 | 9 | 8 | 9 | 8 | 8 | Carta e mochilas funcionam em cena. A pista do quarto nome segue exclusivamente em prosa. |
| 7 | 9 | 8 | 9 | 9 | 9 | 8 | 8 | Causa da falha e cura concordam. O traceback de 094 precisa do texto legível do leitor. |
| 8 | 9 | 9 | 9 | 8 | 9 | 8 | 9 | O quadro de −100 e o quinto cristal fecham a cadeia. Divisão por zero e tratamento ainda dependem do código. |
| 9 | 8 | 7 | 9 | 8 | 9 | 7 | 9 | O guardião desperta numa página e reaparece caído após o combate em prosa. A lacuna visual continua visível apesar da boa composição. |
| 10 | 9 | 8 | 9 | 9 | 9 | 8 | 9 | Recuperação e resgate seguem a ordem correta. O teste final fica em prosa e o epílogo usa um corte sobre a tela. |

## Imagens recuperadas para a montagem anterior

A numeração remete ao [índice com nomes, versões e arquivos originais](indice-auditoria-editorial.md).

| Capítulo | Recuperadas ou recortadas |
| --- | --- |
| Prólogo | 155 (anúncio e página suspeita), 008 (paisagem subjetiva), 113 (retirada do visor), 016 (reação, cota e hesitação), 201 (pedido à IA), 167 (visor), 189 (conexão) e 014 (primeira faixa do suporte). |
| 1 | 166 (classe e chamada de instanciação). |
| 2, 4 | Pranchas do leitor mantidas. |
| 3 | 051 (reteste de 5 a 0 HP). |
| 5 | 078, 081, 082 e 083 (referência, empréstimo, duas espadas e carta). |
| 6 | 090 (três quadros abaixo do balcão). |
| 7 | 095 (cura, mapa e Null). |
| 8 | 101 (entrada negativa). |
| 9 | 103 (guardião derrotado e voz). |
| 10 | 110, 109 e 115 (Null e o portal), 113 (retirada do visor e fala final). |

[Lista de lacunas e briefings](briefings-editoriais.md)

## Exportação

`python tools/montar_edicao_candidata.py DIRETÓRIO` recria o leitor autônomo e a comparação visual. Usa `lxml` e Pillow. O leitor exportado incorpora as imagens e mantém o JavaScript do V40, suas seções, formulários, exercícios e RPG. Abra o HTML depois de baixá-lo. No iPhone, a persistência depende do contexto em que o navegador abre o arquivo e precisa de teste no aparelho.

## Conferência final e lacunas visuais

### Sequência do prólogo conferida

1. A caveira e o botão de download em 155 identificam uma página alternativa suspeita.
2. A barra de progresso e o aviso de instalação de 017 mostram o download e a instalação.
3. O visor, a travessia e a cidade precedem a tentativa de interação e a falha do avatar em 004.
4. Ren tira o visor em 113 e pede ajuda à IA habitual na tela de 201.
5. A cota aparece esgotada em 016. A versão anterior ainda destacava a conversa disponível. A revisão preserva a reação e deixa a impossibilidade de analisar ou corrigir os arquivos na própria interface.
6. Ren hesita, recoloca o visor em 167 e reconecta em 189.
7. O aviso 004 anuncia a recuperação. A janela de 014 confirma o acesso após a reconexão.
8. Ren seleciona o suporte pelo cursor em 014.
9. Lyra aparece alada e abre o editor em 015.
10. A chamada em 166 precede a materialização de Kael em 032, no capítulo 1.

### Decisões após nova comparação

| Lacuna | Evidência e decisão |
| --- | --- |
| Prólogo | 016 e 164 mantinham a conversa disponível. 201 preserva o pedido e a identidade separada da IA, mas não oferece o aviso necessário. Recortar a reação de 016 e compor o aviso como interface legível resolve com letreiramento, sem geração. |
| Capítulo 3 | 053/055 mostram o primeiro golpe e 052/056 já chegam a −15. O impacto de 051, isolado do cabeçalho e das falas de correção, fornece a ação intermediária. Um marcador mostra 25 → 5. No reteste, permanecem somente a preparação e o resultado a zero. Sem geração. |
| Capítulo 7 | 094 mostra o terminal desfocado. 161 apresenta outro erro, de `NoneType`. Um inserto do terminal apresenta a última linha correta junto ao quadro da floresta, preservando a explicação de Python. Sem geração. |
| Capítulo 9 | 105 e 106 mostram o despertar, 103 começa pela queda, 104/107 redesenham o guardião e 129 inclui combatentes extras. Nenhum recorte representa dois golpes coerentes. A prosa já fornece os valores, mas não mostra a ação. Nova arte de dois quadros, entre o despertar e a queda. |
| Capítulo 10 | 109 mostra os retratos bloqueados, 115 enuncia a condição e 197 valida outra sequência. Um novo painel de interface confirma Luna, Mira e Theo ativos e sem duplicatas, imediatamente antes de 108. Sem geração. |

A arte nova do capítulo 9 fica em `edicao-candidata/guardiao.png`. As referências são os originais 105 (despertar) e 103 (queda e passagem). [Prancha 105](../historico/imagens/b8a225e97e37a8b733d1e57d20b9d86706be24b5ee8146a30df55be4eac18ca0.jpg) · [Prancha 103](../historico/imagens/3ec6e9a21037f0445024b10dd2f8ac97e754608a7b7174933615a748196f94b8.jpg) O letreiramento HTML mantém o resultado dos golpes legível em telas pequenas e separado da ilustração. A comparação exportada contém uma seção para cada uma das cinco revisões.
