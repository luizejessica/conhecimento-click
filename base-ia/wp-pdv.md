# webPosto - WP PDV - Perguntas e Respostas


## WP PDV

### O que é «WP PDV» e como funciona?

- Notas de Atualização: Versão atual: 25.10.5.3; Download
- Acessando e conhecendo o WP PDV
  - Tela inicial (WP PDV)
  - Aprimoramentos do PDV
  - Abastecimentos pendentes (WP PDV)
  - Finalizar a venda com cliente identificado
  - Finalizar a venda sem identificar o cliente (WP PDV)
  - Consulta de NFCe no WP PDV
  - Como dar baixa em um abastecimento como Aferição
  - Fechamento de Turno
  - Ajustes e legendas dos Bicos
  - Operações do WP PDV
  - Como alterar a Logo do WP PDV
  - Troca de Valores
- Parametrizações básicas para implantar o WP PDV
- Classificar forma de pagamento em abastecimentos pendentes
- Correção de NFCe com Erro ou em Contingência
- Desconto de produto no WP PDV
- Instalação e Configuração (WP PDV)
  - Postgres 12 (versão recomendada)
  - Postgres 9 (versão obsoleta)
  - Configurações da Automação e Impressora (WP PDV)
  - Configuração de Login com Cartão Identfid no WP PDV
  - Configuração de PDV Auxiliar
  - Configuração do Pulser
  - Medidores de Tanque
  - Carga e Descarga para Telemed
  - Como realizar uma manutenção no Banco de Dados
- Pré-Venda
  - Pré-venda (WP PDV)
  - Pré-venda Direta
- Integração com terminais de Busca de Preço
- Serviço de Automação
  - Configuração Horustech
  - Configuração EZtech
  - Configuração Fusion
  - Como configurar o serviço de automação com dois ou mais concentradores
- Solicitar Recarga de celular
- Impressoras
  - Instalando impressora Elgin I9 pela porta COM
  - Instalando impressora Elgin I9 pelo Spooler
  - Instalando impressora Epson TM-T20 pela porta COM
  - Instalando impressora Epson TM-T20 pelo Spooler
  - Instalando impressora Bematech 4200 pela Porta COM
  - Instalando impressora Bematech 4200 pelo Spooler
  - Instalando impressora Bematech 2800 pela Porta COM
  - Instalando Impressora Sweda SI-250
  - Configuração para imprimir código de barras de abastecimentos via Impressora de Disparo
- Instalação da Gaveta
- Utilizar Base do PMPF para o cálculo dos impostos na venda
- Coleta de Valores
- Assinatura Digital no WP PDV (Mesa Digitalizadora)
- Cartão Identifid

### O que é «Acessando e conhecendo o WP PDV» e como funciona?

Troca de Valores
Como alterar a Logo do WP PDV
Operações do WP PDV
- Como realizar recebimentos de notas e duplicatas no WP PDV
- Atalhos do WP PDV
- Unificar abastecimento no WP PDV
- Consultar tabela de Clientes no WP PDV
- Consulta de Tabela de Produtos no WP PDV
- Como realizar um Suprimento de Caixa no WP PDV
- Como lançar uma Despesa no WP PDV
Ajustes e legendas dos Bicos
Fechamento de Turno
Como dar baixa em um abastecimento como Aferição
Consulta de NFCe no WP PDV
Finalizar a venda sem identificar o cliente (WP PDV)
Finalizar a venda com cliente identificado
Abastecimentos pendentes (WP PDV)
Aprimoramentos do PDV
Tela inicial (WP PDV)


## WP PDV > Acessando e conhecendo o WP PDV

### O que é «Tela inicial» e como funciona?

No PDV, o login pode ser feito de duas maneiras:
- Digitando código de usuário e senha.
- Usando a biometria.
Essas congurações são feitas no Cadastro de funcionário no webPosto.
Após o login e senha será solicitado para fazer a abertura de turno, pressionando [F10]. Depois conrme a abertura do turno. O turno é definido por funcionário.

### Como funciona «Abertura de Caixa» em «Tela inicial»?

Após a abertura do turno, a próxima tela será a de confirmação da abertura de caixa com [F10], todo usuário que “acessar” o PDV pela primeira vez, o sistema ira solicitar essa abertura, independente do turno. Para usar essa função de fechamento de caixa basta pressionar [F7]:

### Como funciona «Informações do PDV» em «Tela inicial»?

Tela principal possui algumas informações do PDV:
1. Parte superior possui data, turno aberto e operador.
2. Logo abaixo os bicos congurados, contendo número do bico, tipo de combustível, quantidade de abastecimentos por turno e abaixo valor do último abastecimento feito.
3. No canto inferior esquerdo é um campo de livre digitação para digitar os atalhos dos bicos ou outras funções que mostraremos mais adiante.
4. No canto inferior direito possui o menu contendo [Venda], [Lançamento], [Caixa/Turno], [Consulta] e [Outros].

### O que significa cada campo de «Tela inicial»?

Os três ícones que ficam abaixo da imagem do PDV, no canto esquerdo superior, indicam o funcionamento dos serviços do Concentrador, Impressora e Integra, da esquerda para a direita. O ícone em verde significa que os serviços estão funcionando plenamente, em amarelo que algum erro está ocorrendo, em vermelho sinaliza algum erro grave ou que o serviço está sem funcionar. Se o ícone da direita estiver em amarelo ou vermelho, as informações do PDV podem não estar sendo integradas no webPosto Retaguarda. Caso algum ícone sinalizador esteja amarelo ou vermelho, será necessário que o Suporte verifique a causa para realizar a correção.

### O que é «Aprimoramentos do PDV» e como funciona?

Acesse os menus do sistema clicando no canto inferior direito, tais como: Venda, Lançamentos, Caixa/Turno, Consulta e Outros:

### Como funciona «Menu Venda» em «Aprimoramentos do PDV»?

Temos todas as operações feitas até agora, só que de uma forma mais manual, para cada operação de venda possui um ícone correspondente.
[Incluir Abastecimento] - serve para abrir a tela de abastecimentos pendentes.
[Incluir produto] - serve para produtos que não são do tipo Combustível.

### Como funciona «Menu Lançamentos» em «Aprimoramentos do PDV»?

Neste menu apresentamos uma variedade de lançamentos financeiros.

### Como funciona «Menu Caixa/Turno» em «Aprimoramentos do PDV»?

Neste menu, você pode facilmente efetuar o fechamento e abertura de caixa e turno.

### O que é «Abastecimentos pendentes» e como funciona?

Digite a letra A-[Abastecimentos] ou B-[Bicos] no canto inferior esquerdo e pressionar [ENTER], será apresentado na tela todos os abastecimentos. Se pressionar a tecla [Barra de Espaço] ou clicando 2x no abastecimento, esse registro será selecionado para tela de venda.
Para apresentar na tela os abastecimentos especícos de um determinado bico basta digitar a letra [B] acompanhado do número do bico e pressionar [ENTER], ou clicar 2x no bico desejado:

### Como funciona «Selecionando abastecimento por valor» em «Abastecimentos pendentes»?

Basta digitar [A] acompanhado pelo valor desejado, caso tenha somente um abastecimento no valor escolhido, o PDV já vai abrir a tela para Fechar a Venda, caso contrário, abrirá a tela para selecionar o abastecimento desejado. Pode ser feito em sequência para vários abastecimentos:

### O que é «Finalizar a venda com cliente identificado» e como funciona?

Basta pressionar a tecla [F12] na tela principal logo após pressionar:
[ F4 ]Identicação da venda - seleciona cliente já cadastrado no sistema [F5] Identicar cliente - liberado para cliente que não está cadastrado no sistema.
Após a Identicação do cliente, já vai aparecer a tela de nalização de venda com o cliente identicado, agora basta selecionar os abastecimentos:

### Como funciona «Selecionando os abastecimentos» em «Finalizar a venda com cliente identificado»?

Se desejar poderá incluir produtos na venda com cliente identicado ou não, utilizando o [F11]:
Finalizando a venda [F10], depois que as formas de pagamentos foram selecionadas, pressione [F10] novamente:
Identicando cliente na tela de fechamento da venda, com abastecimentos já selecionados [F12]:
[F4] Identicação da venda - seleciona cliente já cadastrado no sistema [F5] Identicar cliente - liberado para cliente que não está cadastrado no sistema. Após preencher os dados para Identicação de cliente basta pressionar [F10] para voltar a tela de fechamento da venda.

### Como funciona «Fechando a venda [F10]» em «Finalizar a venda com cliente identificado»?

Selecionar a forma de pagamento desejada e pressionar [F10]:

### O que é «Finalizar a venda sem identificar o cliente» e como funciona?

Com os abastecimentos selecionados, basta pressionar [F10] ou clicar em Fechar Venda, assim o PDV abrirá a tela de Forma de Pagamento para escolher o tipo de pagamento permitido.
Esses tipos de pagamentos podem ser selecionados através das teclas de atalho:
- -Cartão [P]: -Dinheiro [D]; -Cartão [P]
- -Notas [N]: -Cheque [C]; -Cheque pré [H]
- -TEF [T]: -Carta [R]; -Vale [V]
- -Pré-pago [G]

### Como funciona «Usando forma de pagamento diversos [F2]» em «Finalizar a venda sem identificar o cliente»?

Pressionando [F2] o PDV habilitará as formas de pagamentos disponíveis no sistema, assim poderá selecionar mais de um tipo de pagamento, caso queira limpar as formas de pagamento e selecionar outra basta pressionar [F9].
Após selecionar os tipos de pagamentos, será necessário clicar em confirmar ou pressionar [F10], a partir desse momento o sistema irá abrir a tela para impressão da NFCe.

### Como fazer a consulta de NFCe no WP PDV?

Para consultar NFCe feitas, basta pressionar [CTRL] + [E] na tela principal, depois navegar entre as opções: Autorizadas [F1], Contingência [F2], Com Erro [F3], Canceladas [F4], Inutilizadas [F5], Todas [F6].

### Como funciona «Cancelamento da NFCe ou SAT» em «Consulta de NFCe no WP PDV»?

Navegue até a tela de Autorizadas [F1], selecione o registro e na parte inferior da tela de consulta clique em Cancelar, será solicitado o motivo.

### Como funciona «Inutilizando a NFCe» em «Consulta de NFCe no WP PDV»?

Pode ser feita com os documentos em Contingência [F2] ou Com Erro [F3], para fazer esse procedimento basta selecionar o registro e clicar em Inutilizar.

### Como funciona «Corrigindo a NFCe ou cliente» em «Consulta de NFCe no WP PDV»?

Só pode ser corrigido quando a NFCe estiver em Contingência [F2] ou Com Erro [F3] sendo assim basta selecionar o registro e clicar em Corrigir ou Corrigir Cliente. Enviar por E-mail, reimprimir ou visualizar, somente com as notas autorizadas.

### Como dar baixa em um abastecimento como Aferição?

Para fazer aferição, digite B [Bicos] ou A [Abastecimentos] no canto inferior esquerdo da tela principal do PDV. Quando todos os abastecimentos aparecerem na tela, pressione a tecla [A]. Na parte superior da tela de abastecimentos pendentes, surgirá a mensagem: ‘Selecione os abastecimentos para aferição’. Selecione-os usando a [barra de espaço] do teclado.
Após selecionar os abastecimentos para aferição, pressione [A] novamente. Surgirá a mensagem ‘Confirma Abastecimentos como Aferição’. Clique em [SIM].
UWPb5QJ86w.mp4

### O que é «Fechamento de Turno» e como funciona?

No fechamento de Turno a primeira tela que apresenta é a de NFC-e pendente, será necessário corrigir os documentos para que o Caixa no webPosto[Retaguarda] seja fechado:
A tela seguinte é referente às movimentações feitas durante o turno que está sendo fechado, apuração de caixa em valores, encerrantes, aferições, produtos, vendas, cheques, cartões, notas, carta frete, despesas e caixas:
Apurado, apresenta os valores movimentados no caixa, gerando um Valor Disponível que seria o [total da primeira coluna] menos [total da segunda coluna] como segue na imagem:

### Como funciona «Encerrantes» em «Fechamento de Turno»?

Mostra o Inicial e Final do turno, e vendas pendentes por produtos:

### Como funciona «Aferições» em «Fechamento de Turno»?

Lista quantidades, produtos, funcionários de todas aferições feitas.

### Como funciona «Produtos» em «Fechamento de Turno»?

Lista todos os produtos movimentados agrupando-os por grupo e produto.

### Como funciona «Vendas» em «Fechamento de Turno»?

Mostra todas as vendas agrupando-os por forma de pagamento, exemplo:
[Grupo 1] Lista um resumo de todas as formas de pagamento. [Grupo 2] Detalhes de cartões. [Grupo 3] Detalhes de Notas. [Grupo 4] Detalhes em Dinheiro.

### Como funciona «Cartões» em «Fechamento de Turno»?

Apresenta os cartões por Administradora e separando por autorização e cupom:

### Como funciona «Caixas» em «Fechamento de Turno»?

Onde há filtros de turnos do dia, quanto de turnos de datas anteriores:
1- Filtra movimentos de caixa por operador ou caixa. 2 - Filtra por turnos de datas anteriores.
Finalizando o fechamento de Turno, nessa etapa pode ser fechado todos os caixas ou somente o caixa em questão, clicando em [Fechar Caixa Selecionado] ou [Fechar Todos os Caixas], por último pressione [F10] ou clique em [Conrma]. Na próxima tela será solicitado os relatórios para impressão, selecione o relatório ou não, e pressione [F10]:

### O que é «Ajustes e legendas dos Bicos» e como funciona?

Ao pressionar o [botão direito] do mouse abaixo dos bicos, é possível abrir os menus de Legenda e configurações.

### Como funciona «Menu Legenda» em «Ajustes e legendas dos Bicos»?

Mostra todas as legendas de cores dos bicos, de acordo com a movimentação:

### Como funciona «Menu de congurações» em «Ajustes e legendas dos Bicos»?

É possível ajustar a quantidade de linhas e colunas para a apresentação dos ícones dos bicos:
[Linhas +]: aumenta o número de linhas, quanto mais linhas menores serão os ícones. [Linhas - ]: diminui o número de linhas, quanto menos linhas maiores serão os ícones. [Colunas +]: aumenta o número de colunas, quanto mais colunas mais ícones caberão na tela. [Colunas - ]: diminui o número de colunas, quanto menos colunas menos espaço para os ícones.

### O que é «Operações do WP PDV» e como funciona?

Pressionando o [botão direito] do mouse a direita da tela do PDV, é aberto o menu geral, onde possui todas as operações do PDV:

### Como lançar uma Despesa no WP PDV?

Para classificar um plano de contas para lançamentos de despesas na pista basta selecionar o tipo como Despesa Operacional.
Mais informações em Plano de Contas.
No Menu de Lançamentos [F3], há a opção de Despesas [F9], preencha o valor em dinheiro e classifique o plano de conta associado a despesa que está sendo lançada.
Após confirmar será impresso um comprovante.

### Como realizar um Suprimento de Caixa no WP PDV?

Em alguns cenários, é necessário colocar valores em dinheiro no caixa, para isso realizamos o lançamento de um Suprimento. Acesse o Menu de Lançamentos [F3], pelo Menu principal ou diretamente pelo atalho [Ctrl+S].
Selecione a Conta, preencha o valor do suprimento, classifique e digite uma observação caso necessário.

### Como fazer a consulta de Tabela de Produtos no WP PDV?

Para consultar a tabela de produtos no PDV utilize o atalho de teclado [CTRL] + [F6], assim o sistema exibirá uma tela onde os produtos poderão ser filtrados por Estoque, Centro de Custo, Grupo de Produtos, assim como um campo para pesquisar por um produto específico.
Além de listar os produtos é possível exportar os produtos filtrados para arquivo do Excel (XLS) utilizando o atalho [F1], para PDF com o atalho [F2] e imprimir utilizado o atalho [F3].

### Como fazer a consultar tabela de Clientes no WP PDV?

Para consultar a tabela de clientes no PDV, utilize o atalho [CTRL] + [F5], o sistema exibirá uma tela onde será possível pesquisar os clientes e, ao selecioná-lo, verificar diversas informações do mesmo, como Dados Cadastrais [F3], Contatos [F4], Tabela de Preço [F5], Veículos [F7], Motorista [F8] e as vendas realizadas para esse cliente selecionado.
Conheça mais atalhos do PDV clicando aqui.

### O que é «Unificar abastecimento no WP PDV» e como funciona?

Para unificar abastecimentos no PDV utilize o atalho de teclado [CTRL] + [ALT] + [U], o sistema abrirá uma tela onde será possível selecionar os abastecimentos para unificar, conforme exemplo abaixo:
Clicando em Unificar - [F10] o sistema pedirá uma confirmação e fará a unificação dos abastecimentos selecionados para poderem ser baixados como um único abastecimento.
Para unificar os abastecimentos eles devem ser sequenciais, ou seja, possuir encerrantes contínuos, e devem iniciar do mais antigo para o mais novo.

### O que é «Atalhos do WP PDV» e como funciona?

Ao acessar a tela principal do PDV, basta clicar com o botão direito do mouse e navegar até Funções > Configurar Atalhos do PDV. Nessa seção, é possível personalizar os atalhos do PDV, substituindo os atalhos padrões pelos novos 'Atalho Configurado'. Para isso, insira o atalho desejado e confirme a seleção, garantindo que não haja repetições de atalhos.
Para verificar as teclas de atalho de vendas do PDV, basta digitar “?” no canto inferior esquerdo do PDV:

### Como funciona «Abastecimento» em «Atalhos do WP PDV»?

- Abastecimento: DESCRIÇÃO: Aferição; ATALHOS: [A]
- Abastecimento: DESCRIÇÃO: Marcar abastecimento e nalizar; ATALHOS: [Ctrl] + [Enter]
- Abastecimento: DESCRIÇÃO: Finalizar em Dinheiro; ATALHOS: [D]
- Abastecimento: DESCRIÇÃO: Fracionar; ATALHOS: [F]
- Abastecimento: DESCRIÇÃO: Marcar todos; ATALHOS: [M]
- Abastecimento: DESCRIÇÃO: Finalizar em Notas; ATALHOS: [N]
- Abastecimento: DESCRIÇÃO: Finalizar em Carta Frete; ATALHOS: [R]
- Abastecimento: DESCRIÇÃO: Finalizar em Créditos (Vale); ATALHOS: [V]
- Abastecimento: DESCRIÇÃO: Finalizar em Pré-Pago; ATALHOS: [G]
- Abastecimento: DESCRIÇÃO: Finalizar em Cheque-Pré; ATALHOS: [H]
- Abastecimento: DESCRIÇÃO: Filtrar por operador; ATALHOS: [Alt] + [O]
- Abastecimento: DESCRIÇÃO: Finalizar em Cartão (POS); ATALHOS: [P]
- Abastecimento: DESCRIÇÃO: Finalizar em TEF; ATALHOS: [T]
- Abastecimento: DESCRIÇÃO: Finalizar em Cheque; ATALHOS: [C]
- Abastecimento: DESCRIÇÃO: Marcar abastecimento; ATALHOS: [Space]

### Como funciona «Pagamento» em «Atalhos do WP PDV»?

- Pagamento: DESCRIÇÃO: Desconto; ATALHOS: [F4]
- Pagamento: DESCRIÇÃO: Pré-Pago; ATALHOS: [G]
- Pagamento: DESCRIÇÃO: Troco em Vale; ATALHOS: [F8]
- Pagamento: DESCRIÇÃO: Cheque Troco; ATALHOS: Shift + CTRL + T
- Pagamento: DESCRIÇÃO: Limpar Pagamentos; ATALHOS: [F9]
- Pagamento: DESCRIÇÃO: Diversos; ATALHOS: [F2]
- Pagamento: DESCRIÇÃO: Valores; ATALHOS: [Alt] + [V]
- Pagamento: DESCRIÇÃO: Dinheiro; ATALHOS: [D]
- Pagamento: DESCRIÇÃO: Cartão (POS); ATALHOS: [P]
- Pagamento: DESCRIÇÃO: TEF; ATALHOS: [T]
- Pagamento: DESCRIÇÃO: Cheque; ATALHOS: [C]
- Pagamento: DESCRIÇÃO: Notas; ATALHOS: [N]
- Pagamento: DESCRIÇÃO: Carta Frete; ATALHOS: [R]
- Pagamento: DESCRIÇÃO: Créditos (Vale); ATALHOS: [V]
- Pagamento: DESCRIÇÃO: Acréscimo; ATALHOS: [F5]
- Pagamento: DESCRIÇÃO: Cheque-Pré; ATALHOS: [H]

### Como funciona «Telas do Sistema» em «Atalhos do WP PDV»?

- Telas do Sistema: DESCRIÇÃO: Conrma; ATALHOS: [F10]
- Telas do Sistema: DESCRIÇÃO: Cancela; ATALHOS: [Esc]

### Como funciona «Venda» em «Atalhos do WP PDV»?

- Venda: DESCRIÇÃO: Despesas; ATALHOS: [F9]
- Venda: DESCRIÇÃO: Empréstimo; ATALHOS: [F8]
- Venda: DESCRIÇÃO: Vale funcionário; ATALHOS: [Shift] + [Ctrl] + [F]
- Venda: DESCRIÇÃO: Suprimento; ATALHOS: [Ctrl] + [S]
- Venda: DESCRIÇÃO: Pré-pago; ATALHOS: [Ctrl] + [G]
- Venda: DESCRIÇÃO: Serviço; ATALHOS: [Ctrl] + [O]
- Venda: DESCRIÇÃO: Recebimento de clientes; ATALHOS: [Ctrl] + [W]
- Venda: DESCRIÇÃO: Abastecimento manual; ATALHOS: [Ctrl] + [I]
- Venda: DESCRIÇÃO: Vale cliente; ATALHOS: [Shift] + [Ctrl] + [V]
- Venda: DESCRIÇÃO: Ativa/Desativa Contingência; ATALHOS: [Ctrl] + [Alt] + [C]
- Venda: DESCRIÇÃO: Pré-venda; ATALHOS: [Shift] + [Ctrl] + [P]
- Venda: DESCRIÇÃO: Encerrar PDV; ATALHOS: [Ctrl] + [F12]
- Venda: DESCRIÇÃO: Cancelar; ATALHOS: [Esc]
- Venda: DESCRIÇÃO: Novo login; ATALHOS: [Alt] + [F5]
- Venda: DESCRIÇÃO: Congurar atalhos do PDV
- Venda: DESCRIÇÃO: Menu; ATALHOS: [Ctrl] + [A]
- Venda: DESCRIÇÃO: Menu principal - Opções; ATALHOS: [Shift] + [Ctrl] + [F1]
- Venda: DESCRIÇÃO: Troca de preço; ATALHOS: [Ctrl] + [P]
- Venda: DESCRIÇÃO: Abertura de Caixa; ATALHOS: [Alt] + [F7]
- Venda: DESCRIÇÃO: Fechamento de Caixa; ATALHOS: [F7]
- Venda: DESCRIÇÃO: Abertura de Turno; ATALHOS: [Ctrl] + [Alt] + [F7]
- Venda: DESCRIÇÃO: Fechamento de Turno; ATALHOS: [Ctrl] + [F7]
- Venda: DESCRIÇÃO: Movimentação; ATALHOS: [Ctrl] + [F2]
- Venda: DESCRIÇÃO: Lançamentos; ATALHOS: [Ctrl] + [F3]
- Venda: DESCRIÇÃO: Nf-e; ATALHOS: [Ctrl] + [F]

### Como funciona «Outros» em «Atalhos do WP PDV»?

- Outros: DESCRIÇÃO: Estornar Aferição; ATALHOS: [Alt] + [R]
- Outros: DESCRIÇÃO: Importar/Excluir Inforlub; ATALHOS: [SHIFT]+ [I]
- Outros: DESCRIÇÃO: Exportar Inforlub; ATALHOS: [SHIFT] + [E]
- Outros: DESCRIÇÃO: Funções TEF; ATALHOS: [Alt] + [A]
- Outros: DESCRIÇÃO: Configurações do PDV; ATALHOS: [Alt] + [P]
- Outros: DESCRIÇÃO: Excluir Abastecimento; ATALHOS: [Ctrl] + [Alt] + [A]
- Outros: DESCRIÇÃO: Troca de Valores; ATALHOS: [Ctrl] + [Alt] + [T]
- Outros: DESCRIÇÃO: Abre Gaveta; ATALHOS: [Alt] + [G]
- Outros: DESCRIÇÃO: Reimprimir Último; ATALHOS: [Alt] + [Y]
- Outros: DESCRIÇÃO: Grupo/Produto; ATALHOS: [Ctrl] + [Alt] + [L]
- Outros: DESCRIÇÃO: Ativa/Desativa NFe; ATALHOS: [Ctrl] + [Alt] + [N]
- Outros: DESCRIÇÃO: Ativa/Desativa Contingência; ATALHOS: [Ctrl] + [Alt] + [C]
- Outros: DESCRIÇÃO: OS webOil; ATALHOS: [Alt] + [W]
- Outros: DESCRIÇÃO: OS JetOil; ATALHOS: [Ctrl] + [J]
- Outros: DESCRIÇÃO: Resgate KMV; ATALHOS: [Ctrl] + [Alt] + [K]
- Outros: DESCRIÇÃO: Bloquear leitura do Concentrador; ATALHOS: [Ctrl] + [B]

### Como realizar recebimentos de notas e duplicatas no WP PDV?

É possível realizar recebimentos de Notas e Duplicatas diretamente pelo webPostoPDV.

### Como realizar um recebimento no webPostoPDV?

No menu Lançamentos [F3] do webPostoPDV, é possível realizar o recebimento de Notas e Duplicatas de um cliente. Para isso, identifique o cliente utilizando o atalho [Ctrl + W] e, em seguida, selecione a opção Receber Notas [1].
Selecione o cliente que deseja receber notas ou duplicatas.
Selecione o(s) registro(s) que deseja realizar o recebimento, e após isso selecione as formas de recebimento, que poderão ser:
Dinheiro [F1], Cheque [F2], Cartão [F3] que poderá ser via TEF ou POS, Vale [F8], Pré-Pago [F9], Transferência [F11] ou Carta Frete [F12].
Após isso serão exibidas as respectivas telas de cada prazo.
Exemplo do comprovante de Recibo de Pagamento que será impresso e entregue ao cliente.

### Como funciona «Recebimento de títulos da Matriz e Filial» em «Como realizar recebimentos de notas e duplicatas no WP PDV»?

No webPostoPDV, é possível visualizar os títulos a receber tanto da Matriz quanto da Filial, desde que a matriz esteja devidamente configurada na filial. Para isso, acesse a filial desejada e, na aba Faturamento/NFe, selecione a Matriz correspondente.
Em Administração -> Rede -> Financeiro, marque a opção “Recebimento no PDV exibir Títulos da Matriz/Filial”.
Após a configuração, as notas e duplicatas da Matriz e Filial serão exibidas para realizar o recebimento.

### Como alterar a Logo do WP PDV?

Para inserir sua Logo no webPostoPDV, crie uma pasta como o nome de "imagens" com letras minúsculas na pasta C:\Quality conforme o caminho abaixo.
Cria a pasta e coloque o nome "imagens" com os caracteres minúsculos.
Dentro da pasta imagens, insira o arquivo da logo no formato PNG, com o nome "CaixaLivre.png" com a resolução máxima de 619x332 px.
Reinicie o seu webPostoPDV e pronto, a logo está inserida!

### O que é «Troca de Valores» e como funciona?

Para utilizar a opção de Troca de Valores vá no Menu Outros-[F6]. Selecione o Cliente, Entradas e Saídas e pelos atalhos ([F1], [F2], [F3]…).
- Atalho: Tipo de Entrada; Atalho; Tipo de Saída
- [F1]: Cheque; [F5]; Serviço
- [F2]: Dinheiro; [F6]; Cheque Troco
- [F3]: Carta Frete; [F7]; Vale
- [F4]: Vale; [F8]; Dinheiro
- [F9]: Cartão; [Shift + F12]; Transferência Bancária
- [F11]: TEF
- [F12]: Transferência Bancária

### Como funciona «Comprovantes» em «Troca de Valores»?

Ao final do processo irá imprimir os comprovantes de Troca de valores e Entrada e a Saída escolhida.

### Como funciona «Taxa» em «Troca de Valores»?

O campo “Taxa” apresenta o valor a ser descontado do total devolvido ao cliente.
Este valor, que pode ser fixo ou percentual, é configurado no cadastro da administradora.
Por padrão o desconto é em valor fixo, marcado a caixa de seleção ao lado fará que o desconto seja percentual.


## WP PDV

### O que é «Parametrizações básicas para implantar o WP PDV» e como funciona?

Esta página orienta o cadastro e as configurações iniciais para colocar o PDV do webPosto em funcionamento. Aqui você encontrará os passos para cadastrar funcionários e permissões, registrar produtos (LMC/LMP e fiscais) e configurar tanques, bombas e bicos. Também descrevemos a configuração do PDV para emissão fiscal, incluindo as chaves essenciais de NFC-e (CSC, ID do CSC e séries) e, quando aplicável, SAT/NFC-e.

### Como funciona «Criação de Rede e Filial» em «Parametrizações básicas para implantar o WP PDV»?

Verifique o IDQ da Rede, o IDQ da Filial e o CPNJ antes de iniciar as configurações. Caso precise criar uma base nova, confirme com o Cliente e o Comercial se é uma Rede nova ou uma adição de Filial a uma Rede existente. Em seguida, no site do https://www.qualityautomacao.com.br/parceiro/#/filial.

### Como funciona «Cadastro de Rede» em «Parametrizações básicas para implantar o WP PDV»?

No site dos Parceiros em Rede, clique no + no canto inferior direito e informe:
- Nome: nome da rede,
- Usuário: nome do usuário usado para suporte,
- Senha: senha padrão do suporte (escolhida pela revenda ou suporte),
- Parceiro: nome do parceiro (geralmente o nome da revenda ou empresa),
- Salvar

### Como funciona «Cadastro de Filial» em «Parametrizações básicas para implantar o WP PDV»?

Acesse o Portal de Parceiros:
- Selecione a Rede existente ou crie uma nova (caso não exista).
- Em Filial clique no botão + (canto inferior direito).
- Preencha os campos essenciais (Nome Fantasia, Razão Social, Regime Tributário, CNPJ, Inscrição Estadual, CEP, Endereço completo).
- Clique em Salvar.
Caso necessite de criar uma Rede e/ou Filial nova será necessário informar as seguintes informações para o responsável de cadastros:
- Nome Fantasia
- Razão Social
- Regime tributário
- CNPJ
- Inscrição Estadual
- CEP
- Endereço Completo (incluíndo número)
- Nome do proprietário e telefone de contato
- Nome da Rede e IDQ (Caso seja adição de Filial em uma Rede)

### Como funciona «Cadastro de Funcionários» em «Parametrizações básicas para implantar o WP PDV»?

Para o funcionamento do PDV, é importante cadastrar os funcionários: Cadastro de Funções e Funcionários
O cliente cadastra os funcionários; o suporte cadastra apenas o funcionário “Quality”, configurado para usar o PDV com todas as permissões e senha padrão para dar suporte ao PDV do cliente.

### Como cadastrar Funcionário?

Caminho: Cadastro>funcionário> inserir
Insira as informações do colaborador que usará o PDV e selecione Utiliza PDV.
Após habilitar a opção Utiliza PDV, uma nova aba chamada Config. PDV aparecerá. Nela, escolha uma senha para o funcionário e defina suas permissões. Também é possível usar as permissões do cadastro de função. Por fim, salve o cadastro.

### Quais permissões são necessárias para «Parametrizações básicas para implantar o WP PDV»?

No cadastro de Funcionário ao marcar a opção Usar permissões do cadastro de Função, irá puxar as configurações de permissão feitas em: Cadastro > Função > Inserir
A principal diferença na configuração de permissão por Função é que ela ocorre por Rede. Para redes grandes, com filiais onde o modelo de Função é padronizado, essa configuração é útil, especialmente em escritórios centralizados.
Permissões por Função economizam tempo quando funcionários da mesma função têm as mesmas permissões, reservando a configuração individual pelo cadastro de Funcionários de permissão para casos excepcionais.

### Como funciona «Cadastro de Produto LMC / Produto» em «Parametrizações básicas para implantar o WP PDV»?

Um passo importante é o cadastro do produto LMC (Livro de movimentação de combustível). Para fazer o cadastro do produto LMC, basta entrar na tela de Configurações > Produto LMC/LMP, clicar em Inserir na tela de cadastro que abrir.
Na tela do cadastro do Produto LMC/LMP, basta colocar a descrição do produto (combustível) e selecionar o tipo de combustível. Em sequência irá selecionar a ordem que será cadastrada no LMC, que por padrão, gasolina comum sempre será 1.

### O que é «Classificar forma de pagamento em abastecimentos pendentes» e como funciona?

No webPostoPDV é possível classificar qual forma de pagamento foi o abastecimento antes de Fechar a Venda, para ativar esta função no Cadastro do PDV marque a chave [PDV-Classifica PgtosnaTela de Venda] como SIM.

### Como funciona «Uso no webPostoPDV» em «Classificar forma de pagamento em abastecimentos pendentes»?

Na tela de abastecimentos selecione o modo que deseja classificar o abastecimento e marque com o [espaço].
Para classificar um abastecimento como Nota pressione [3], marque o abastecimento com o [Espaço], e depois clique [3] novamente. Com o atalho [Alt] + [3] é possível visualizar os abastecimentos classificados como Notas.

### Como funciona «Atalhos» em «Classificar forma de pagamento em abastecimentos pendentes»?

Abaixo segue os atalhos de classificação e filtro dentro da tela de Abastecimentos Pendentes.
- Classificar como dinheiro: [1]
- Classificar como cartão: [2]
- Classificar como notas: [3]
- Classificar como não classificado: [0]
- Filtrar classificação dinheiro: [Alt] + [1]
- Filtrar classificação cartão: [Alt] + [2]
- Filtrar classificação notas: [Alt] + [3]
- Filtrar classificação não classificado: [Alt] + [0]

### Como resolver «Correção de NFCe com Erro ou em Contingência»?

Indicação no Ponto de Venda da presença de Nota Fiscal do Consumidor eletrônica em modo de contingência e/ou com erro.

### Como funciona «Verificando e corrigindo NFCe em contingência» em «Correção de NFCe com Erro ou em Contingência»?

Será necessário determinar se a NFCe apresenta algum erro ou se está operando em modo de contingência. Para verificar se está em contingência, é preciso selecionar a opção Contingência [F2], escolher um período no filtro de datas e clicar no ícone de busca. Caso o sistema retorne resultados, isso indica que as notas estão em contingência. Nesse caso, basta selecionar o cupom desejado e clicar em Corrigir para fazer a correção individual ou optar por corrigir todas de uma vez clicando em Corrigir Todas. Por outro lado, se a busca não trouxer resultados, significa que não há cupons em contingência.
Verifique se o PDV não está operando em Modo Contingência.

### Como funciona «Verificando e corrigindo NFCe com erro» em «Correção de NFCe com Erro ou em Contingência»?

Será necessário determinar se a NFCe apresenta algum erro ou se está em contingência. Para identificar possíveis falhas, selecione a opção "Com Erro" [F3], escolha um período no filtro de datas e clique na lupa para efetuar a busca. Caso o sistema retorne resultados, isso indica que as notas estão com erro. Nesse caso, selecione o cupom e clique em Corrigir para resolver o problema individualmente ou em Corrigir Todas para corrigir todos de uma vez. O sistema irá mostrar o erro que está impedindo o envio, o qual também pode ser visualizado na coluna "Motivo".
Após realizar a correção no retaguarda aguarde um momento até que o Integra atualize os dados corrigidos no PDV.
Então volte ao PDV e clique novamente no botão “Corrigir”.
NFCe com erro ou em contingência podem impedir que o fechamento do Caixa/Turno seja integrado ao Retaguarda.

### O que é «Desconto de produto no WP PDV» e como funciona?

Para um funcionário poder aplicar descontos em produtos no ponto de venda (webPostoPDV), é essencial conceder a permissão "Efetuar Descontos". Essa autorização pode ser atribuída em dois locais distintos, dependendo da forma como as permissões do funcionário estão sendo gerenciadas. As permissões podem ser configuradas no cadastro do funcionário ou na função atribuída a ele no sistema.

### Quais permissões são necessárias para «Desconto de produto no WP PDV»?

Para conceder a permissão, acesse a guia Cadastros e depois Funcionários. Em seguida, busque pelo funcionário que terá a permissão e clique na guia “Config. PDV”, pesquise pela permissão “desconto” e marque a caixa de seleção, conforme exemplo abaixo:

### Quais permissões são necessárias para «Desconto de produto no WP PDV» (Concessão de permissão no Cadastro de Função)?

Para conceder a permissão, neste caso, primeiramente será necessário identificar a qual função o funcionário está vinculado, para isso acesse a guia Cadastros e depois Funcionários. Em seguida, busque pelo funcionário que terá a permissão e clique na guia Dados (3) e verifique a Função do Funcionário (4), conforme exemplo abaixo:
Após a identificação da Função do Funcionário, será necessário acessar o Cadastro de Funções (1) que fica na parte direita da guia Cadastros, pesquisar pela função vinculada ao cadastro do funcionário, depois consultar por desconto (3) e marcar a caixa de seleção correspondente (4), conforme exemplo abaixo:
Feito isso, basta salvar, aguardar alguns minutos e reiniciar o PDV para as configurações entrarem em vigor.

### Como funciona «Atribuir desconto a um produto ou grupo de produtos» em «Desconto de produto no WP PDV»?

O próximo passo é atribuir o desconto a um produto ou grupos de produtos. No Retaguarda em Cadastros > Desconto, inclua os produtos que deseja conceder desconto no campo “Produtos com desconto”. Em seguida, informe o percentual máximo de desconto no campo “Desconto”.
Se o percentual máximo de desconto for igual para todos os produtos de um determinado grupo, pode ser usado o botão [Modificar em Lote], para modificar o porcentual de desconto máximo de todos os produtos.

### Como funciona «Desconto na tela de Forma de Pagamento do webPostoPDV» em «Desconto de produto no WP PDV»?

Para liberar esse desconto, vá em cadastro de PDV, na aba configurações, e altere a chave [PDV - Permite desconto no fim do cupom] para “SIM”. Assim, o desconto será aplicado no final do cupom, não apenas item a item.

### Como fazer a instalação e Configuração?

- Postgres 12 (versão recomendada)
- Postgres 9 (versão obsoleta)
- Configurações da Automação e Impressora (WP PDV)
- Configuração de Login com Cartão Identfid no WP PDV
- Configuração de PDV Auxiliar
- Configuração do Pulser
- Medidores de Tanque
- Carga e Descarga para Telemed
- Como realizar uma manutenção no Banco de Dados


## WP PDV > Instalação e Configuração (WP PDV)

### O que é «Postgres 12 (versão recomendada)» e como funciona?

Download do Guia de Instalação em PDF: Guia de Instalação PDV/PAY

### O que é «Postgres 9 (versão obsoleta)» e como funciona?

Depois de feitas todas as configurações no webPosto, agora sim é o momento de instalar o webPostoPDV. Siga o passo a passo abaixo para a instalação básica do webPosto PDV e Integra. Após essa instalação são necessárias outras configurações, como a instalação do serviço de automação, impressora, entre outros.

### Qual é o passo a passo de «Postgres 9 (versão obsoleta)»?

Abaixo temos um passo a passo simplificado de instalação do webPostoPDV, sem a instalação de impressora e outros serviços, apenas para integração do banco até o momento de efetuar o login.
1. Fazer o download do QualitySetup2018.exe e executar o arquivo;
2. Instalar o postgresqlx64 dentro da pasta instala em C:\Quality\instala com o usuário postgres e senha 123456;
3. Abrir o PGAdmin III e restaurar o banco limpo com o arquivo banco_limpo.backup localizado na pasta instala;
4. Após isso, fazer o download em http://arquivo.qualityautomacao.com.br/PDV/Versoes/ de uma versão mais recente e instalar o webPostoPDV e o Integra;
5. Abrir o configurador do integra e digitar o IDQ e o CNPJ;
6. Instalar o integra e iniciar, enquanto estiver rodando tentar abrir o PDV uma vez durante o processo;
7. Aguardar a mensagem "Fim Volta pra a Thread" no LOG do integra;
8. Abrir o PDV;

### Como funciona «Setup PDV» em «Postgres 9 (versão obsoleta)»?

Deve ser baixado o Setup do PDV QualitySetup2018.exe que está no FTP:
Depois de baixados os arquivos, execute o setup, é necessário selecionar a versão do Postgres que vai ser instalado (32 ou 64 bits), ou se é uma instalação sem Postgres.
ATENÇÃO!
O banco de dados só pode ser instalado em um único computador por filial e a instalação do postgres será feita com a senha 123456na porta 5432, caso não queira utilizar estas configurações, faça a instalação do postgres manualmente.
De qualquer forma dentro da pasta instalahá o instalador do Postgres 32 e 64 bits e o banco limpo, se a instalação não for realizada pelo instalador instale o Postgres e restaure o banco limpo manualmente.
Depois basta executar o Atualizador, ele irá baixar a versão mais Atual do PDV.

### Como funciona «Instalação do PostgreSQL» em «Postgres 9 (versão obsoleta)»?

1. Ao realizar a instalação do PDV via 2 - QualitySetup2018.exe http://arquivo.qualityautomacao.com.br/PDV/Instaladores/ na pasta instalacontém o instalador do PostgreSQL e outros arquivos necessários;
2. Após o download, abra C:\Quality\instala e instale o postgresql-9.5.4-2-windows ou o postgresql-9.5.4-2-windowsx64;
3. Clique em Next até chegar a parte em que você selecionará o local da pasta a ser salvo.
4. Em selecionar número de porta, é como padrão utilizado 5432, e senha 123456.
5. Aguarde finalizar a instalação e no fim desmarque a opção “StackBuilder…”e clique em Finish.

### Como funciona «Criar o banco e restaurar o banco limpo» em «Postgres 9 (versão obsoleta)»?

1. Acesse o programa pgAdminIII instalado no computador.
2. Ao abrir o pgAdminIII selecione o server e clique 2x sobre ele.
3. Ao abrir o servidor irá pedir a senha que você criou na instalação.
4. A senha solicitada será a que você criou durante a instalação (123456). Em seguida clique em OK.
5. Ao abrir o servidor, selecione “databases” e clique com o botão direito do mouse e selecione “New Database” para criar um banco de dados.
6. Ao abrir a tela de criar um banco de dados, coloque como nome do banco de dados selecionado por você. Como padrão utilizamos “posto” para pista e “loja” para loja ou conveniência Em seguida clique em OK.
Após criar o banco de dados, selecione ele e clique com o botão direito e vá em Restore;
Ao abrir a janela de “restore” selecione o arquivo de banco limpo, localizado na pasta instaladentro da C:\Quality, e clique em “restore”.
Após realizado o backup clique em Done.

### Como funciona «Baixando o SetupPDV Serviços e atualizando webPostoPDV e Integra» em «Postgres 9 (versão obsoleta)»?

Agora é necessário baixar o arquivo “SetupPDVServiços.exe” da versão mais recente disponível que se encontra no FTP.
Executar o setup, marcar apenas o webPosto PDV e o serviço do integra e depois em Avançar.

### Como funciona «Identificando o IDQ da Filial» em «Postgres 9 (versão obsoleta)»?

Primeiro passo é entrar na Página do Parceiro através do http://www.qualityautomacao.com/parceiro/ acessando o cadastro de Filial e pesquisar a Filial que está sendo incluída, no exemplo abaixo está sendo instalado a filial Treinamento, com o IDQ 1889.
Será necessário o IDQ e o CNPJ do posto para fazer a instalação do integra.
https://youtu.be/pen7ZDu_Bqo

### Não conseguiu instalar?

Em caso de continuar as dúvidas, leia nossos manuais, ou entre em contato com o suporte.

### Como fazer a instalação do PgAdmin III para o webPostoPDV?

1. Ao realizar a instalação do PDV via 2 - QualitySetup2018.exe http://arquivo.qualityautomacao.com.br/PDV/Instaladores/ na pasta instalacontém o instalador do PostgreSQL e outros arquivos necessários;
2. Após o download, abra C:\Quality\instala e instale o postgresql-9.5.4-2-windows ou o postgresql-9.5.4-2-windowsx64;
3. Clique em Next até chegar a parte em que você selecionará o local da pasta a ser salvo.
4. Em selecionar número de porta, é como padrão utilizado 5432, e senha 123456.
5. Aguarde finalizar a instalação e no fim desmarque a opção “StackBuilder…”e clique em Finish.

### Como criar um novo banco e restaurar um banco limpo?

1. Acesse o programa pgAdminIII instalado no computador.
2. Ao abrir o pgAdminIII selecione o server e clique 2x sobre ele.
3. Ao abrir o servidor irá pedir a senha que você criou na instalação.
4. A senha solicitada será a que você criou durante a instalação (123456). Em seguida clique em OK.
5. Ao abrir o servidor, selecione “databases” e clique com o botão direito do mouse e selecione “New Database” para criar um banco de dados.
6. Ao abrir a tela de criar um banco de dados, coloque como nome do banco de dados selecionado por você. Como padrão utilizamos “posto” para pista e “loja” para loja ou conveniência Em seguida clique em OK.
Após criar o banco de dados, selecione ele e clique com o botão direito e vá em Restore;
Ao abrir a janela de “restore” selecione o arquivo de banco limpo, localizado na pasta instaladentro da C:\Quality, e clique em “restore”.
Após realizado o backup clique em Done.

### Como realizar um Backup do banco de dados?

1. Selecione o banco de dados que deseja criar o backup.
2. Clique com o botão direito sobre ele e em seguida em backup.
3. Ao abrir a janela de backup selecione onde o backup será salvo no computador e em Encoding selecione UTF8. Por fim clique em Backup e aguarde o término.

### Como criar um novo banco e restaurar um backup no PgAdmin III?

Este procedimento detalha o processo de criar um banco novo e restaurar um backup de um banco de dados que já estava com dados e funcionando junto ao webPostoPDV
1. Acesse o programa pgAdminIII instalado no computador.
2. Ao abrir o pgAdminIII selecione o server e clique 2x sobre ele.
3. Ao abrir o servidor irá pedir a senha que você criou na instalação.
4. A senha solicitada será a que você criou durante a instalação (123456). Em seguida clique em OK.
Abra o SQL queries
Atenção! É imprescindível copiar e executar o comando abaixo para criar o usuário de suporte. A data em VALID UNTIL poderá ser a data do dia.
CREATE ROLE suporte WITH NOSUPERUSER CREATEDB NOCREATEROLE INHERIT LOGIN NOREPLICATION NOBYPASSRLS CONNECTION LIMIT 10 VALID UNTIL '2023-03-20 23:59:59-03'
Cole e clique em Execute query.
Desconecte do server e conecte novamente para aparecer a nova Login Rule de Suporte.
1. Ao abrir o servidor, selecione “databases” e clique com o botão direito do mouse e selecione “New Database” para criar um banco de dados.
2. Ao abrir a tela de criar um banco de dados, coloque como nome do banco de dados selecionado por você. Como padrão utilizamos “posto” para pista e “loja” para loja ou conveniência Em seguida clique em OK.
Após criar o banco de dados, selecione ele e clique com o botão direito e vá em Restore;
Ao abrir a janela de “restore” selecione o banco de dados que deseja restaurar e clique em “restore”.
Após realizado o backup clique em Done.

### O que é «Configurações da Automação e Impressora» e como funciona?

É necessário abrir o arquivo PDV.INI, e selecionar o código do PDV, e o banco de dados.
Para abrir a tela de configuração, basta pressionar[Ctrl]+[A] > Outros> Configuração do PDV
Depois fazer a configuração da automação, e da impressora do cliente.
https://youtu.be/1ftr-kXisek

### Como fazer a configuração de Login com Cartão Identfid no WP PDV?

Baixar o aplicativo TCU para a leitura do cartão em https://arquivo.qualityautomacao.com.br/PDV/Extras/Concentrador/TCU_Service.exe
Quando for abrir o PDV para logar é necessário encerrar o aplicativo.
Passar o cartão no sensor em um bloco de notas para descobrir o código identifid.
2025-08-08 16-49-48.mkv
Configurar o cartão identifid no cadastro do funcionário para poder realizar o login.
Configurar as Chaves de configpista: [PDV-Login com cartão Identifid] [PDV-Porta sensor de login com cartão Identifid] [PDV-Porta leitor cartão identfid]
Após as chaves e o identifid estar cadastrado no cadastro do funcionário, abrir o PDV e passar no sensor conectado ao computador.
2025-08-08 16-44-03.mkv

### Como fazer a configuração de PDV Auxiliar?

Cadastrar um novo PDV, marcando a opção auxiliar.
Estas são algumas chaves necessárias para configuração do PDV:
[PDV-Caixa Individual] [PDV-Código do PDV Master] [PDV-Código do PDV Principal p/ baixa de Estoque] [PDV-Este é um PDV Auxiliar]

### Como configurar «Configuração de PDV Auxiliar»?

Cadastrar um novo PDV.
Estas são algumas chaves necessárias para configuração do PDV.
[PDV-Abre novo Turno automaticamente] [PDV-Caixa Individual] [PDV-Número de Turnos do PDV] [PDV-Visualiza Abastecimentos de todos PDV’s]

### Como funciona «Instalação do Setup e configurando o PDV» em «Configuração de PDV Auxiliar»?

Baixar o arquivo 2- QualitySetup2019.exe do PDV do FTP na pasta PDV/ Instaladores: instalar o Setup marcando apenas a opção [PDV auxiliar sem postgres]
Depois de instalado abrir o arquivo C:\Quality\conf\PDV.inie configurar o PDV que vai ser utilizado e o IP de onde está o banco de dados e o nome do banco de dados.

### Como funciona «Banner no PDV espelho» em «Configuração de PDV Auxiliar»?

Para esse cenário o PDV precisa estar acima da versão 25.10
Primeiro passo é inserir a imagem desejada no sistema. Para isso vai em Cadastros -> Imagens e clique em Inserir.
Após abrir a tela para inserir a imagem, de um duplo clique onde esta informando o número 1 e selecione a imagem desejada, de um nome para esse banner e clique em Salvar.
Cadastros -> PDV “Nessa tela será selecionado o PDV que será configurado o espelho” - Como exemplo irei mostrar como se fosse o PDV 001
1. Ao acessar o PDV que será configurado, clique na aba Tela Espelho para incluir o banner.
“É possível fazer a pesquisa com o nome do banner que foi descrito no passo acima ao adicionar a imagem no sistema.”
Nessa tela é possível inserir até 5 banners para ficar passando no PDV espelho.

### Como funciona «inserir imagens de produtos para ficar a mostra no rodapé da tela espelho.» em «Configuração de PDV Auxiliar»?

Para essa etapa o processo é semelhante o de cima, porém na tela de inserir a imagem no sistema, ao invés de adicionar a imagem no banner, será adicionado no “Imagem Padrão”
Essa imagem do produto é possível adicionar ela tanto no cadastro do produto específico, quanto no cadastro de grupos de produto.

### Como fazer a configuração do Pulser?

Entrar na Página do Parceiro, entrar em no cadastro de Filial e pesquisar o IDQ da Filial que está sendo incluída.

### Como funciona «Baixando os Arquivos do Pulser» em «Configuração do Pulser»?

Para baixar os arquivos do Pulser, basta acessar o FTP e buscar o arquivo PulserWeb.rar

### Como funciona «Configurando e Instalando o Serviço» em «Configuração do Pulser»?

- Extraia os arquivos na pasta C:\Quality, e o arquivo veeder.ini na pastaC:\Quality\Conf
- Depois abra o CMD como Administrador e execute o PulserWeb.exe.
- Depois é necessário, alterar o arquivo veeder.ini, para informar as configurações de comunicação com o Medidor, como protocolo de comunicação, as configurações de comunicação de Rede ou da Porta COM e o IDQ da Unidade de Negócio.

### Como funciona «Configurando os Tanques» em «Configuração do Pulser»?

Depois basta entrar no cadastro de Tanques no webPosto, e marcar a opção Utiliza Medidor, e informar o código do tanque no Medidor. Caso não apareça a medição com a numeração de Referência do Tanque em Código Medidor, retire os zeros e insira somente o número.

### O que é «Medidores de Tanque» e como funciona?

Faça o download do serviço de leitura (QualityPulserWeb) através do link FTP e extraia os arquivos na pasta C:\Quality, e o arquivo veeder.ini na pasta C:\Quality\Conf.
Execute como Administrador os arquivos instala.bat e posteriormente o Start_servico_pulser.bat.Com os arquivos extraídos e o serviço instalado, acesse o arquivo veeder.ini, para informar as configurações de comunicação com o medidor, como protocolo de comunicação, as configurações de comunicação de Rede ou da Porta COM e o IDQ da Unidade de Negócio.
Mais informações em Configuração do Pulser

### Como funciona «Veeder Root» em «Medidores de Tanque»?

O veeder root pode ser integrado através de rede ou comunicação serial(Com).
CONFIGURAÇÃO
Esta chave é responsável por definir se o equipamento será integrado através de rede. [REDE]=NO
//Protocolo do Equipamento [PROTOCOLO]=VEDEER_ROOT
No caso de comunicação via rede, o IP e Porta devem ser informados nestas chaves [IP]=192.168.137.92 [PORTA_SOCKET]=10001
No caso de comunicação via serial, as a porta e frequência da porta devem ser configurados nestas chaves. [PORTA]=Com4 [BITSPORSEGUNDO]=9600 [PARIDADE]=n [BITSDADOS]=7 [BITSPARADA]=1
Log [LOG]=YES [TEMPO]=3000 [POSICAO]=1 Número Unidade Negócio [UNIDADE_NEGOCIO]=1
[TANQUES] REFERENCIA=001;002;003;004;005;006;
A informação que vem após “REFERENCIA”, na chave [TANQUES], identifica quais tanques o medidor fará leitura, no caso de clientes que possuírem mais de medidor. No Veeder.ini do outro serviço devem ser referenciados os outros tanques. Caso o posto tenha dois medidores, com um lendo os tanques de 01 a 06 e outro de 07 a 12, um arquivo “.ini” ficaria “REFERENCIA=001;002;003;004;005;006;” e o outro arquivo “REFERENCIA=007;008;009;010;011;012;” (Sempre terminando com “;”) Cada serviço hospedado em um servidor.
Configuração de comunicação via serial
Montar um cabo serial, máximo 15m, e conectar entre a saída "DIRECT" DO CONSOLE TLS e o PC.
Desligar a chave da senha da RS-232 que está no canto superior direito da CPU do console TLS- colocar chave nº [3] na posição "OPEN".
Verificar se as configurações das portas do programa de comunicação estão compatíveis com a configuração do console TLS.
1 - Aperte a tecla [MODE do teclado do TLS até aparecer "MODO CONFIG" e aperte [FUNÇÃO Função]; 2 - Digite a senha solicitada - padrão - 0123456 ou 000000 [ENTER]; 3 - Aperte a tecla [FUNCTION] até aparecer "CONFIG. DAS COMUNICAÇÕES" e aperte a tecla [ENTER]; 4 - Aperte a tecla [STEP] até aparecer "Config. Da Porta Serial" e aperte [ENTER]; 5 - Aperte a tecla <PRINT> para imprimir as configurações; 6 - Posicionar as teclas da chave de segurança conforme abaixo.

### Como funciona «Eztech Vision» em «Medidores de Tanque»?

O medidor de tanque EZTech faz comunicação apenas via REDE.
CONFIGURACAO
Esta chave é responsável por definir se o equipamento será integrado através de rede. [REDE]=YES
Protocolo do Equipamento [PROTOCOLO]=EZTECH
No caso de comunicação via rede, o IP e Porta devem ser informados nestas chaves [IP]=192.168.137.92 [PORTA_SOCKET]=10001
Via serial não disponível nos medidores EZTech
[PORTA]=Com4 [BITSPORSEGUNDO]=9600 [PARIDADE]=n [BITSDADOS]=7 [BITSPARADA]=1
Log [LOG]=YES [TEMPO]=3000 [POSICAO]=1
Número Unidade Negocio [UNIDADE_NEGOCIO]=1
Para medidores da EzTech na configuração do código do medidor no cadastro de tanques colocar apenas o número sem o 0 à esquerda.

### Como funciona «RSP - Supervisor MVC» em «Medidores de Tanque»?

O medidor de tanque RSP faz comunicação apenas via REDE.
CONFIGURACAO
Esta chave é responsável por definir se o equipamento será integrado através de rede. [REDE]=YES
Protocolo do Equipamento [PROTOCOLO]=RSP
No caso de comunicação via rede, o IP e Porta devem ser informados nestas chaves [IP]=192.168.137.92 [PORTA_SOCKET] =11401 O padrão para a chave PORTA_SOCKET do RSP é [11401].
Via serial [PORTA]=Com4 [BITSPORSEGUNDO]=9600 [PARIDADE]=n [BITSDADOS]=7 [BITSPARADA]=1
Log [LOG]=YES [TEMPO]=3000 [POSICAO]=1
Número Unidade Negocio [UNIDADE_NEGOCIO]=1

### Como funciona «Telemed» em «Medidores de Tanque»?

O medidor de tanque TELEMED faz comunicação apenas via SERIAL.
CONFIGURACAO
Esta chave é responsável por definir se o equipamento será integrado através de rede. [REDE]=YES
Protocolo do Equipamento [PROTOCOLO]=TELEMED_V1 ou TELEMED _V2
No caso de comunicação via rede, o IP e Porta devem ser informados nestas chaves Configurações TCP-IP não são necessárias para a integração TELEMED. É necessário configurar a senha de 6 dígitos e cada equipamento tem uma. //Configurações Rede [IP]=192.168.137.92 [PORTA_SOCKET]=10001 SENHA=123456
Via Serial [PORTA]=Com4 [BITSPORSEGUNDO]=1200 [PARIDADE]=odd [BITSDADOS]=7 [BITSPARADA]=1 I [NTERVALO_ENTRE_LEITURAS]=60 [TEMPO]=60000 [POSICAO]=1
Log [LOG]=YES [TEMPO]=24000 [POSICAO]=1 Número Unidade Negocio [UNIDADE_NEGOCIO]=1

### Como funciona «MEDLIQ» em «Medidores de Tanque»?

O medidor de tanque MEDLIQ faz comunicação apenas via SERIAL.
CONFIGURACAO
Esta chave é responsável por definir se o equipamento será integrado através de rede. [REDE]=NO
Protocolo do Equipamento [PROTOCOLO]=MEDLIQ ou MEDTEST
No caso de comunicação via rede, o IP e Porta devem ser informados nestas chaves Configurações TCP-IP não são necessárias para a integração MEDLIQ. [IP]=192.168.137.92 [PORTA_SOCKET]=10001
Via serial [PORTA]=Com4 [BITSPORSEGUNDO]=9600 [PARIDADE]=n [BITSDADOS]=8 [BITSPARADA]=1
Log [LOG]=YES [TEMPO]=3000 [POSICAO]=1
Número Unidade Negocio [UNIDADE_NEGOCIO]=1

### Como funciona «FUSION» em «Medidores de Tanque»?

REQUISITOS
-.NET 4.0 (Link: http://www.microsoft.com/en-us/download/details.aspx?id=17851) -Visual Studio 2013 (Link: https://www.microsoft.com/en-us/download/details.aspx?id=40784) (Realizar instalação das versões 32 e 64 bits do windows)
CONFIGURAÇÃO
A DLL Fusion funciona pra Windows 32 e 64 bits. Coloque o arquivo FusionClass.dll na pasta c:\Quality (Disponível no FTP dentro da pasta Fusion)
Para registrar a DLL FUSION: a pasta.NET padrão fica localizada em: C:\windows\Microsoft.NET\Framework\v4.0.30.319 Sendo assim, abra o CMD como administrador e digite:
cd c:\windows\Microsoft.NET\Framework\v4.0.30.319 RegAsm.exe /codebase c:\quality\FusionClass.dll /tlb
Se o comando for executado com sucesso, será gerado um arquivo TLB na pasta e exibirá mensagem de êxito.
Após realizar o processo de registro, copie os arquivos FusionClass.dll e FusionClass.tlb da pasta c:\Qualitytambém para a pasta c:\Quality\Interface.
É possível realizar o teste de conexão utilizando a ferramenta disponibilizada no FTP na pasta Fusion (FusionClassUsageExample.exe), para sabermos se a.dll foi registrada com sucesso. [PROTOLOCO]=FUSION

### Como funciona «EXCELbr» em «Medidores de Tanque»?

O medidor de tanque EXCELbr faz comunicação via API. Basta configurar conforme os campos destacados abaixo, dentro do arquivo veederem “C:\Quality\Conf”.

### O que é «Carga e Descarga para Telemed» e como funciona?

O Controle de Carga e Descarga de Combustível, tem o objetivo de receber os dados da nota fiscal na hora que o combustível é descarregado no tanque, com intuito de gerar uma impressão com os dados da nota (Nº, dados do veículo, analise de qualidade do combustível, 1ª medição, 2ª medição, comparativo entre as medições 1 e 2).
Ainda não tem integração com o retaguarda, o sistema irá fazer uma leitura do Tanque antes do descarregamento do combustível e outra leitura após o descarregamento do combustível.
Para configuração do Carga e Descarga será necessário:
Configurações do arquivo veeder.ini na pasta C:\Quality\Conf
[PROTOCOLO]=TELEMED [LER_DESCARGA] = YES [UNIDADE_NEGOCIO]=0000000
Criar atalho do pulser na área de trabalho, no mesmo atalho clicar com o botão direito do mouse, depois clicar em Propriedades, e na janela que abrir clicar na aba Atalho.
Depois no campo de Destino adicionar a palavra CARGAe salvar, como no exemplo: C:\Quality\PulserWeb.exe CARGA
Comprovante que será impresso:
Vídeo do funcionamento da integração:

### Como realizar uma manutenção no Banco de Dados?

Alguns erros podem ser corrigidos com uma manutenção no banco de dados, abaixo segue exemplo de erro e como realizar a operação.
Para realizar a manutenção no banco de dados da filial (denominado “posto” ou “loja”), siga os seguintes passos:
1. Clique com o botão direito do mouse sobre o banco de dados desejado.
2. Selecione a opção “Maintenance”.
3. Na seção “Maintenance operation”, escolha “VACUUM”.
4. Em “VACUUM options”, marque as opções “FULL”, “FREEZE” e “ANALYZE”.
Essas ações realizam uma limpeza completa no banco de dados, otimizando o uso de espaço em disco e melhorando a eficiência das operações futuras.
pgAdmin3_NmA9b62KJO.mp4


## WP PDV > Pré-Venda

### O que é «Pré-venda» e como funciona?

No Menu Outros-[F6] é possível Incluir Pré-Venda, ou pelo atalho [Ctrl] + [Alt] + [P]
Irá a tela de Pré-Venda, sendo possível incluir uma Pré-Venda- [F4] ou um Orçamento- [F6].

### Como funciona «Baixando a pré-venda» em «Pré-venda»?

Para baixar pré-vendas no QualityPDV, basta acessar o menu de consulta de NFC-e através no atalho [Ctrl] + [Shift] + [P] ou [Ctrl] + [A] > Consultas > Pré-Venda
Ao selecionar a Pré-Venda, a venda será carregada para ser quitada no webPostoPDV.

### Como funciona «Atalhos» em «Pré-venda»?

Lançamento de Pré-VendasPara a criação de pré-vendas, tecle [F4] ou clique em [Incluir]Em seguida, informe o cliente e tecle [Enter], o foco será direcionado para o campo de produto, neste momento o produto pode ser selecionado.O lançamento de produtos pode ser realizado através dos atalhos:[Insert] - Habilita o lançamento de um novo produto;[F8] - Confirma o lançamento do produto;[F6] - Exclui um produto da pré-venda.Para cancelar o lançamento de um produto, tecle [Esc] ou clique no botão [Cancelar]Com todos os produtos lançados, tecle [F10] para finalizar o lançamentoBuscando e alterando uma Pré-VendaPara acessar uma pré-venda já salva, clique Consultar [F3] ou digite o número da pré-vendaSelecione a pré-venda e clique Alterar[F5].A pré-venda é alterada para bloqueada enquanto estiver em edição, impedindo que outros PDV's acessem.Caso um produto seja marcado para ser excluído e fizer parte da pré-venda já salva, ficará…

### O que é «Pré-venda Direta» e como funciona?

Para instalar e configurar o PDV de pré-venda, basta utilizar o Atualizador do WP PDV e Serviços e marcar a opção webPostoPreVenda. Configure o PDV Master e o as informações de conexão com o banco de dados.
Após informar os dados para configuração, o sistema já pode ser aberto.

### Como funciona «Login» em «Pré-venda Direta»?

O Login do Pré-Venda é semelhado ao do webPosto PDV, basta preencher o Usuário e Senha do próprio webPosto PDV.
Ao logar irá aparecer a tela abaixo:
Na tela principal da Pré-Venda, estão disponíveis as seguintes opções:
- Converter Orçamento em Pré-Venda [F9]: Converte um Orçamento em Pré-Venda (somente por dentro do webPosto PDV)
- Incluir Orçamento [F6]: Inclui um Orçamento (somente por dentro do webPosto PDV)
- [Dados Adicionais]: Local destinado ao lançamento dos dados do veículo, tais como nome, placa, km e observações
- Finalizar [F10]: Concluir o lançamento ou alteração de uma pré-venda
- [Operações]: Destinado à cancelamento de pré-vendas em aberto e desbloqueio de pré-vendas bloqueadas por outros PDVs
- Consultar [F3]: Utilizado para realizar consultas e acessar pré-vendas já criadas
- Alterar [F5]: Alterar uma pré-venda já criada
- Incluir [F4]: Criar uma nova pré-venda
- [Imprimir]: Imprime um resumo da pré-venda

### Como funciona «Lançamento de Pré-Vendas» em «Pré-venda Direta»?

Para a criação de pré-vendas, tecle [F4] ou clique em [Incluir]
Em seguida, informe o cliente e tecle [Enter], o foco será direcionado para o campo de produto, neste momento o produto pode ser selecionado.
O lançamento de produtos pode ser realizado através dos atalhos:
[Insert] - Habilita o lançamento de um novo produto;
[F8] - Confirma o lançamento do produto;
[F6] - Exclui um produto da pré-venda.
Para cancelar o lançamento de um produto, tecle [Esc] ou clique no botão [Cancelar]
Com todos os produtos lançados, tecle [F10] para finalizar o lançamento

### Como funciona «Buscando e alterando uma Pré-Venda» em «Pré-venda Direta»?

Para acessar uma pré-venda já salva, clique Consultar [F3] ou digite o número da pré-venda
Selecione a pré-venda e clique Alterar[F5].A pré-venda é alterada para bloqueada enquanto estiver em edição, impedindo que outros PDV's acessem.
Caso um produto seja marcado para ser excluído e fizer parte da pré-venda já salva, ficará vermelho.
Ao acessar uma pré-venda, esta pode ter 5 situações possíveis:
Orçamento - a pré-venda é somente um orçamento;
Aberta - A pré-venda está gravada e ainda não foi baixada;
Baixada - A pré-venda já foi quitada;
Bloqueada - A pré-venda está em processo de baixa ou está sendo alterada no PDV em questão, ou em outro PDV;
Cancelada - A pré-venda foi cancelada.

### Como funciona «Excluindo e desbloqueando pré-vendas» em «Pré-venda Direta»?

Na opção Operações, o usuário pode excluir definitivamente uma pré-venda ou desbloquear uma pré-venda. se um PDV estiver acessando uma pré-venda e por algum motivo ter o acesso ao sistema interrompido abruptamente, esta pré-venda permanecerá com sua situação bloqueada, nesses casos é utilizada a [opção Operações]>[Desbloquear Pré-Venda]


## WP PDV

### Como funciona a integração «Integração com terminais de Busca de Preço» com o webPosto?

O serviço webPostoBuscaPreco é responsável pela integração com equipamentos de consulta de preços, permitindo a leitura do código de barras e a exibição do valor do produto ao cliente. O funcionamento ocorre por meio da geração automática de um arquivo .txt, contendo os dados atualizados de produtos e respectivos preços, consumido pelos equipamentos integrados.
Atualmente, o serviço é homologado para dispositivos das fabricantes Sweda, Gertec e Elgin.

### Como funciona «Baixar e instalar» em «Integração com terminais de Busca de Preço»?

Primeiramente, baixe o instalador de serviços no link abaixo.
https://s3.amazonaws.com/arquivo.qualityautomacao.com.br/PDV/Servicos/SetupServicos.exe
Depois de baixado, execute, selecione o serviço webPostoBuscaPreco e Instale normalmente.
Após instalado, será criado um ícone na Área de trabalho, com nome de configurador webPostoBuscaPreco. Execute-o para fazer as primeiras configuração
Caso o serviço já esteja instalado, utilize o atualizador de serviços mais recente presente no link abaixo.
http://arquivo.qualityautomacao.com.br/PDV/Versoes/webPostoPDV/

### Como configurar «Integração com terminais de Busca de Preço»?

Logo após, selecione a fabricante do Leitor de preço.
Após selecionado a fabricante, vá em Configurar Serviço>Instalar Serviço
Após isso vá em Configurar Conexão>Conectar, selecione o banco e pressione Salvar.

### Como configurar «Integração com terminais de Busca de Preço» (Configurações extras)?

O configurador será fechado, sendo necessário abri-lo novamente. Após inicia-lo novamente, inicie o serviço em Configurar Serviço>Iniciar Serviço.
O serviço atualiza os preços de produtos com código de barras de cinco em cinco minutos, sendo possível aumentar ou diminuir o tempo.

### Como funciona «Verificando funcionamento» em «Integração com terminais de Busca de Preço»?

Caso deseje conferir o funcionamento do serviço, em Configurações do serviço selecione Simular leitura.
Após isso confira se os preços estão corretos na Pasta C:\Quality\Tmpno arquivo de nome PriceTab
- Elgin
- Sweda
- Gertec

### O que é «Serviço de Automação» e como funciona?

Primeiro passo é baixar o arquivo “SetupServicos.exe” que está no FTP Após baixar, execute o setup marcando apenas o [Serviço Automação]

### Como funciona «Configurando e Instalando o Serviço» em «Serviço de Automação»?

No menu iniciar do Windows, basta buscar pelo Configurador - webPostoLeituraAutomação e abrir com Administrador.
A primeira vez que abrir o serviço de automação, ele vai pedir para conectar com o banco de dados. Preencha as informações e depois clique em [Conectar].
É necessário cadastrar a automação que o cliente está utilizando, clicando em incluir - [F1].
Agora preencha com as informações do concentrador que o cliente utiliza, atualmente o sistema está habilitado para os Concentradores conforme a lista abaixo:
- EZTECH
- COMPANYTECH
- VWTECH
- IONICS
- HIRO
- FUSION
- VLTECH
Caso esteja configurando um cliente que está utilizando a automação pelo PDV e vai passar a utilizar o serviço, coloque a mesma configuração que está no PDV.
Algumas automações, quando é alterado a porta TCP ou de REDE para SERIAL, ela volta a mandar todos os abastecimentos que estão guardados na memória da automação. Depois entrar em [Configurar Serviço], instalar e iniciar o serviço.

### Como funciona «Configurando o PDV» em «Serviço de Automação»?

Acesse a tela de configuração do PDV e abra as Configurações [Alt] + [P].
Basta selecionar que é um PDV do tipo Pista e a automação é um serviço.


## WP PDV > Serviço de Automação

### Como fazer a configuração Horustech?

Primeiro passo é baixar os arquivos do FTP os arquivos CBCManager2K9.exe e HRSConsole Vr1.7.01
Execute o programa HRSConsole Vr1.7.01 após descompactar o arquivo do download, para identificar o IP e a porta TCP que a automação está utilizando na rede, entrando em Iniciar > Conectar Ethernet.
Na próxima tela irá identificar o IP e a porta TCP da Automação, este IP e porta será utilizado na configuração da automação.
Agora vamos acessar o programa CBCManager2K9.exe, a senha é calculada (ANO) – (MÊS) – (DIA) – (HORA)= Senha Ex. 09:21 do dia 19/04/2021, (2021)-(04)-(19)-(09) = 1989, nesse caso a senha é 1989). Ou acesse o este link para obter a senha. E entramos com o IP da Automação e clicar em Conectar Ethernet.
Agora vamos identificar o código de cada bico, é necessário liberar (caso tenha identifid) e levantar o bico, no momento que ele estiver levantado, o campo de visualização na coluna bico vai trazer o código do Bico.
Agora é só ir em cadastro do Bico do webPosto, e preencher o campo de “Cod. Concentrador” com o código de cada bico respectivamente.
Agora no webPostoPDV, vamos configurar a automação entrando nas configurações do PDV e configurar a automação, com o IP e porta que pegamos no HRS Console.
Para utilizar o serviço de automação é necessário colocar apenas a opção que a automação é um serviço e fazer as configurações de conexão no serviço.

### Como fazer a configuração EZtech?

Primeiro passo, é necessário que o EZForecourt esteja instalado e configurado no Computador. O Sistema vai utilizar a DLL do EZTECH direto da pasta C:\EZForecourt
Para pegar o código dos bicos, é necessário abrir o EZMonitore utilizar exatamente os códigos dos bicos que estão sendo exibidos no EZmonitor.
Agora é só ir no cadastro do Bico do WebPosto e preencher o campo de “Cod. Concentrador” com o código de cada Bico respectivo.
Acesse as configurações e efetuar o cadastro da automação. Em “Concentrador conectado a este PDV” vamos marcar o modelo “EZTECH”, configurar o “Tipo de Conexão” como “Rede” e preencher o “IP do concentrador” e “Porta TCP do concentrador” com o IP e porta que o EZTECH está utilizando.

### Como fazer a configuração Fusion?

-.NET 4.0 (Link: http://www.microsoft.com/en-us/download/details.aspx?id=17851)
-Visual Studio 2013 (Link: https://www.microsoft.com/en-us/download/details.aspx?id=40784)
A DLL Fusion funciona pra Windows 32 e 64 bits.

### Como configurar «Configuração Fusion»?

Coloque o arquivo FusionClass.dll na pasta c:\Quality
Para registrar a DLL FUSION: a pasta.NET padrão fica localizada em: C:\windows\Microsoft.NET\Framework\v4.0.30.319
Sendo assim, abra o CMD como administrador e digite:
1 - cd c:\windows\Microsoft.NET\Framework\v4.0.30.319 2 - RegAsm.exe /codebase c:\quality\FusionClass.dll /tlb
Se o comando for executado com sucesso, será gerado um arquivo TLB na pasta e exibirá mensagem de êxito.

### Como configurar «Configuração Fusion» (Configurar Serviço de AutomaçãoBaixando o Setup do serviçoPrimeiro passo é baixar o arquivo “SetupServicos.exe” que está no FTP Após baixar, execute o setup marcando apenas o [Serviço Automação]Configurando e Instalando o ServiçoNo menu iniciar do Windows, basta buscar pelo Configurador - webPostoLeituraAutomação e abrir com Administrador.A primeira vez que abrir o serviço de automação, ele vai pedir para conectar com o banco de dados. Preencha as informações e depois clique em [Conectar].É necessário cadastrar a automação que o cliente está utilizando, clicando em incluir - [F1].Agora preencha com as informações do concentrador que o cliente utiliza, atualmente o sistema está habilitado para os Concentradores conforme a lista abaixo:Caso esteja configurando um cliente que está utilizando a automação pelo PDV e vai passar a utilizar o serviço, coloque a mesma configuração que está no PDV.Algumas automações, quando é alterado a porta TCP ou de REDE para SERIAL, ela volta a mandar todos os abastecimentos que estão guardados na memória da automação. Depois entrar em [Configurar Serviço], instalar e iniciar o serviço.Configurando o PDVAcesse a tela de configuração do PDV e abra as Configurações [Alt] + [P].Basta selecionar que é um PDV do tipo Pista e a automação é um serviço.Consulta no Banco de Dados Local)?

Para o concentrador Fusion, é necessário pegar o último código de registro para a leitura dar sequência nos abastecimentos e configurar na coluna [con_cd_ultimo_reg] da tabela concentrador.
No nosso banco, tal informação pode ser coletada na tabela abastecimentos, coluna [regcbc] exemplo:
select controle,regcbc from abastecimentos order by controle desc limit 1
Caso esteja sendo implantado de outro software, é necessário coletar a informação com terceiros para ser configurado um número valido na coluna [con_cd_ultimo_reg] da tabela [Concentrador]

### Como funciona «Caso apareça “Bico não encontrado” no Log do serviço de Automação» em «Configuração Fusion»?

Este erro aconteceu, pois na sequência não tem a bomba 47 que estava retornando no log, da 46 a próxima é a 59.
Preencher o campo Bomba com o número adequado.

### Como configurar o serviço de automação com dois ou mais concentradores?

Este manual visa orientar a configuração do serviço de automação e dos dados do banco local em cenários com dois ou mais concentradores conectados, bem como em situações que envolvem dois bancos de dados.
Recomendamos utilizar o DBeaver para realizar as operações no banco de dados conforme descrito neste manual.

### Como funciona «Múltiplos concentradores sem uso de DLL (exemplo: Concentradores da Companytec)» em «Como configurar o serviço de automação com dois ou mais concentradores»?

1. Cadastrar os dois concentradores no serviço de automação, cada um com seu respectivo endereço de IP.
2. Obter os números dos concentradores na tabela “concentrador” ou coluna “Id“ do serviço de automação.
select con_cd_concentrador,con_ds_ip from concentrador;
1. Na tabela bombas, é necessário informar na coluna “ bic_cd_concentrador” os concentradores vinculados aos respectivos bicos “ codcb”. Mesmo que os concentradores sejam diferentes, recomenda-se utilizar códigos de bico “ codcb ” distintos para cada um.
select codbom,bic_cd_concentrador,codcb from bombas order by codcb asc;

### Como funciona «Múltiplos concentradores com DLL (exemplo: concentradores da Eztech)» em «Como configurar o serviço de automação com dois ou mais concentradores»?

Quando utilizados concentradores por DLL, é necessário ter um serviço de automação “webLeituraAutomacao” em computadores diferentes conectado a cada concentrador. Utilize o script abaixo para identificar os concentradores, endereços de IP e MAC gravado para cada concentrador.
select con_cd_concentrador,con_ds_ip,con_ds_mac from concentrador;
Para registrar o novo MAC em outra máquina, é necessário primeiro parar o serviço de automação na máquina onde o MAC está atualmente gravado, após isso defina a célula con_ds_concentrador de um dos concentradores como NULL. Em seguida, inicie o serviço na nova máquina para que o MAC seja registrado automaticamente no campo que está como NULL.
A mensagem “Serviço já instalado em outro PC” continuará aparecendo no Log do “webLeituraAutomacao”, porém não afetará o funcionamento do serviço.


## WP PDV

### O que é «Solicitar Recarga de celular» e como funciona?

Solicitação para permitir a recarga de celular para solicitar a configuração, o cliente precisa fazer uso de TEF.
É preciso saber qual a integradora do cliente e junto a integradora é preciso solicitar Ativação GwcelTef. Após a Quality retornar com os dados preenchidos na Sitef, basta agora nas configurações do PDV, marcar a opção para permitir recarga de celular.

### Como configurar «Solicitar Recarga de celular»?

Depois de habilitado a chave, a opção de recarga irá aparecer no PDV em lançamentos - [F3], também poderá ser ativado diretamente pelo atalho Shift + Ctrl + R. Após os lançamentos, é possível observar os valores totalizados em Serviços e na aba Serviços dentro do fechamento de caixa.

### O que é «Impressoras» e como funciona?

- Instalando impressora Elgin I9 pela porta COM
- Instalando impressora Elgin I9 pelo Spooler
- Instalando impressora Epson TM-T20 pela porta COM
- Instalando impressora Epson TM-T20 pelo Spooler
- Instalando impressora Bematech 4200 pela Porta COM
- Instalando impressora Bematech 4200 pelo Spooler
- Instalando impressora Bematech 2800 pela Porta COM
- Instalando Impressora Sweda SI-250
- Configuração para imprimir código de barras de abastecimentos via Impressora de Disparo


## WP PDV > Impressoras

### O que é «Instalando impressora Elgin I9 pela porta COM» e como funciona?

Este manual contempla passo a passo de instalação da impressora Bematech 4200 pelo Spooler
Primeiro passo é baixar os arquivos ELGIN_I7-I9.rar e ELGIN Printer Driver_v-1.6.6.exe no FTP através do link http://arquivo.qualityautomacao.com.br/PDV/Extras/Elgin/ Fazer a instalação do programa, selecionando o modelo da impressora, no caso é I9.
Fazer a instalação do programa, ELGINUtilitySetup V1.2.2.12.exe.Abra o Elgin Utility, clique em “Configurações Avançadas”, e depois em “Configurações Porta USB”, marque a opção “Porta Serial Virtual” e clique em Configurar.
Desligue a Impressora e instale o programa PL2303_Prolific_DriverInstaller_v1.6.0.exe, depois abra o Gerenciador de Dispositivos e ligue a impressora, verificar se foi criado a porta virtual.
Abra novamente o programa Elgin Utility e adicione uma nova impressora selecionando a opção COM, a porta criada no gerenciador de dispositivos e Baud Rate 38400.
Depois na configuração do PDV, na aba Impressora Não Fiscal e configurar com o modelo Epson e no campo de porta preencher com a porta criada.

### O que é «Instalando impressora Elgin I9 pelo Spooler» e como funciona?

Este manual contempla passo a passo de instalação da impressora Elgin I9 pelo Spooler
Primeiro passo é baixar os arquivos ELGIN_I7-I9.rar no FTP através do link http://arquivo.qualityautomacao.com.br/PDV/Extras/Elgin/. Fazer a instalação do programa ELGIN Printer Driver_v-1.6.6.exe, selecionando o modelo da impressora, no caso é a I9.
Depois na configuração do PDV, na aba Impressora Não Fiscal e configurar com o modelo Epson e no campo de porta preencher com o nome da impressora Criada.

### O que é «Instalando impressora Epson TM-T20 pela porta COM» e como funciona?

Este manual contempla passo a passo de instalação da impressora Epson TM-T20 pela porta COM
Primeiro passo é baixar os arquivos TM-T20-Utility_1.50.exe, DRIVER-TMUSB700a.zip, TMVirtualPortDriver850a.zip no FTP através do link http://arquivo.qualityautomacao.com.br/PDV/Extras/Epson/
Faça a instalação dos 3 programas.
Entrar no programa Epson TM-T20 Utility, adicionar a porta e depois clicar em OK, depois clicar em Comunicação I/F e marcar a opção Vender Class e clicar em Definir.
Depois entrar no programa, Epson TM Virtual Port, para criar a porta COM.
Depois escolher uma porta que não esteja sendo utilizada e clicar em [Assign Port], depois selecionar a impressora e clicar em [OK].
Depois na configuração do PDV, na aba Impressora Não Fiscal e configurar com o modelo Epson e a porta Virtual Criada.

### O que é «Instalando impressora Epson TM-T20 pelo Spooler» e como funciona?

Este manual contempla passo a passo de instalação da impressora Epson TM-T20 pelo Spooler
O primeiro passo é baixar os arquivos TM-T20-Utility_1.50.exe, DRIVER-TMUSB700a.zip, SPOOLER_APD_456cEWM.zip no FTP.
Faça a instalação dos programas TM-T20-Utility_1.50.exe e DRIVER-TMUSB700a.zip. Entrar no programa Epson TM-T20 Utility, adicionar a porta e depois clicar em [OK]. Clique em [Comunicação I/F] e marque a opção [Vender Class] e clique em [Definir].
Depois fazer a instalação do Spooler “APD_456cE.exe”, na parte de configuração da Impressora, clicar em [Add], depois selecionar o modelo da impressora e depois concluir a instalação.
Depois, acesse a configuração do PDV, na aba Impressora Não Fiscal e configure com o modelo Epson no campo de porta preencher com o nome da impressora criada.

### O que é «Instalando impressora Bematech 4200 pela Porta COM» e como funciona?

Este manual contempla passo a passo de instalação da impressora Bematech 4200 pela porta COM
Primeiro passo é baixar o driver no FTP através do link http://arquivo.qualityautomacao.com.br/PDV/Extras/Bematech/
Depois entrar no Gerenciador de Dispositivos e atualizar o driver da Bematech com o arquivo baixado.
Depois entrar no configurador do PDV e selecionar a porta que foi instalada.
https://youtu.be/Uerk5PaX3Nw

### O que é «Instalando impressora Bematech 4200 pelo Spooler» e como funciona?

Este manual contempla passo a passo de instalação da impressora Bematech 4200 pelo Spooler
Primeiro passo é baixar o driver BematechSpoolerDrivers_v4.5.0.0.zip. no FTP através do link http://arquivo.qualityautomacao.com.br/PDV/Extras/Bematech/.
Basta efetuar a instalação do Spooler. Depois entrar no configurador do PDV e selecionar o nome da impressora no campo de porta.

### O que é «Instalando impressora Bematech 2800 pela Porta COM» e como funciona?

Este manual contempla passo a passo de instalação da impressora Bematech 2800 pela porta COM
Baixe os arquivos Bematech-Printer-SettingTool-v1.4.zip e Driver-Impressora-Bematech-MP-2800-TH-v1.3.zip através do FTP
Primeiro, execute o Driver-Impressora-Bematech-MP-2800-TH-v1.3.zip e clique em [avançar] até chegar na tela a seguir:
Selecione a opção [Instalar Driver de porta USB serial virtual] e então em [Avançar] até que o software volte à tela anterior.
Clique então em [Instalar driver de impressora] e [Avançar] até que a tela a seguir seja mostrada. Nessa, selecione a porta serial virtual e clique em [Instalar].
Após a instalação, abra o “Bematech Printer Setting Tool” e então se conecte, primeiramente através de comunicação USB normalmente. Selecione então “Modo UTP” e mude para “Modo VCOM” e então clique em [Configura modo USB]
Aperte o botão [ReiniciaR]. Quando a impressora religar, a opção de comunicação USB estará desabilitada. Feche e abra novamente o software “Bematech Printer Setting Tool”. Selecione agora a comunicação serial na parte superior do software, assim como a porta que está sendo utilizada para a porta virtual e o “Baudrate” ditado pelas DIP switches.
Depois de entrar no configurador do PDV, selecionar a porta que foi instalado e a velocidade da porta, e para esta impressora é necessário utilizar o modelo da impressora como Epson.

### O que é «Instalando Impressora Sweda SI-250» e como funciona?

Para configurar a impressora Sweda SI-250, precisa baixar o driver no FTP
Descompactar a pasta DRIVER_SI-150_x86_x64.zip que foi baixado do FTP.
Próximo passo é prosseguir com a instalação do Driver Sweda:
No final da instalação do Driver será solicitado para selecionar a porta, escolha USB:
Na última tela do Setup basta clicar em Install:
Próximo passo, entrar em Impressoras e Scanners do Windows e copiar o nome da impressora:
Último passo é configurar no WebpostoPDV, entrando em Configuração PDV – Impressora não Fiscal:
-Modelo da Impressora: Epson -Porta: Sweda Printer

### Como fazer a configuração para imprimir código de barras de abastecimentos via Impressora de Disparo?

Configurações necessárias para a impressão de abastecimentos para baixa via leitura do código de barras no PDV. Ao final do abastecimento próximo ao Bico terá uma impressora de disparo, onde o frentista irá entregar ao cliente o cupom do abastecimento para ele ir realizar o pagamento do seu abastecimento.

### Como funciona «Cadastro de Impressora de Disparo» em «Configuração para imprimir código de barras de abastecimentos via Impressora de Disparo»?

O primeiro passo é cadastrar a Impressora de Disparo com o Modelo, Porta, Velocidade e se Corta Papel ou não.

### Como funciona «Cadastro de Bico» em «Configuração para imprimir código de barras de abastecimentos via Impressora de Disparo»?

No cadastro de Bico é necessário vincular a Impressora de Disparo em todos os bicos que se deseja utilizar a função.

### Como funciona «Serviço da Impressora de Disparo» em «Configuração para imprimir código de barras de abastecimentos via Impressora de Disparo»?

Para realizar a impressão da comanda de abastecimento, o serviço da Impressora de Disparo deve ser instalado no servidor ou na estação de trabalho conectada a impressora. Este serviço é essencial para a comunicação e o disparo das impressões.

### Como funciona «Cadastro de PDV» em «Configuração para imprimir código de barras de abastecimentos via Impressora de Disparo»?

No cadastro de PDV deverá ser vinculado a Impressora de Disparo.

### Qual é o passo a passo de «Configuração para imprimir código de barras de abastecimentos via Impressora de Disparo»?

Para ler o código de barras do abastecimento basta digitar “ Q ” na linha de comando do webPosto PDV, e realizar a leitura do abastecimento conforme o vídeo abaixo.
https://youtu.be/4Wd3o5lA0Ho


## WP PDV

### Como fazer a instalação da Gaveta?

Para instalação da gaveta, Conecte o cabo RJ11 na saída presente impressora fiscal, o cabo é parecido com o de internet, porem menor.
Feita a conexão ative a gaveta na configuração do PDV que utiliza.
O funcionário deve possuir a permissão para abrir a gaveta, presente no cadastro de funcionários.
Executando essas configurações ao finalizar a venda a gaveta será aberta normalmente, ao finalizar uma venda e imprimir o cupom ela será aberta, e ao apertar a tecla de atalho [Alt+G]
Por questões de segurança a Gaveta possui a chave [PDV-Permite Venda somente com Gaveta Fechada] não permitindo a venda, a menos que a gaveta esteja fechada.
Chave só funciona corretamente caso a impressora esteja configurada como SERIAL

### O que é «Utilizar Base do PMPF para o cálculo dos impostos na venda» e como funciona?

Para configurar o parâmetro da fonte de cálculo do imposto ser o PMPF para emissão de NFe pelo Retaguarda vá em Administração > Filial > Parâmetros Fiscais > Fonte de Cálculo do Impostoe selecione [PMPF].
No Retaguarda realize o cadastro do PMPF para os produtos LMC conforme o conteúdo do link a seguir:
https://www.confaz.fazenda.gov.br/legislacao/atos-pmpf
Para realizar o cadastro clique em inserir e preencha as informações de acordo com o ATO COTEPE/PMPF vigente conforme o UF de domicílio da Filial.

### Como configurar «Utilizar Base do PMPF para o cálculo dos impostos na venda»?

[PDV-Usar Base PMPF para calculo dos impostos na venda] = SIM

### O que é «Coleta de Valores» e como funciona?

No webPostoPDV é possível realizar a coleta de valores para Sangrias emitidas.
Em Lançamentos F3 > Coleta de valores.
Ao clicar em Confirmar - F10 todas as sangrias na tela de Realizar coleta irão para a coleta.
O sistema exibirá uma mensagem de confirmação alertando que todas as sangrias entrarão na coleta.
Em Coletas realizadasé possível ver a Data/Hora, o número de registros e o valor total.

### Como funciona «Fechamento de Caixa» em «Coleta de Valores»?

Na aba Sangria quando houver coletar terá a Data e Hora da coleta.

### Como funciona «Relatório de Sangria» em «Coleta de Valores»?

Quando filtrar por Data de Coleta irá aparecer todas as sangrias que foram realizadas a coleta.

### O que é «Assinatura Digital no WP PDV (Mesa Digitalizadora)» e como funciona?

Configurações necessárias para a utilização dos recursos da Assinatura Digital na finalização da venda com forma de pagamento promissória.
Configurações necessárias:
1 - WebPosto > Cadastros Clientes > Frota
2 - WebPosto > Cadastros > PDV > Configuração
3 - Instalação do equipamento para assinatura digital.
Modelo utilizado nos testes: TS460.
Outros modelos e drives no site do fabricante:https://www.sigpluspro.com/index.html Sugestão de Driver a ser utilizado:
Exemplo de uso no PDV
4- Instalação do equipamento para Assinatura Digital.
Modelo utilizado nos testes: HUION (Série H)
Outros modelos e drives no site do fabricante
Obs.: Mesa Digitalizadora Huion (Série H)
Informações sobre a mesa WACOM: Assinatura Digital com Mesa Digitalizadora WACOM

### O que é «Cartão Identifid» e como funciona?

Permitido logar no sistema com o Cartão Identifid, após leitura do mesmo por um leitor TCU.
Para cadastrar o Cartão, ir em webPosto Retaguarda>Configurações>Cartão Identfidinserir e preencher as informações do Cartão.

### Como funciona «Cartão Aferição» em «Cartão Identifid»?

Tipo de Cartão Aferiçãoem Cadastro de Cartão Identfid, abastecimentos feitos com esse cartão já recebem baixa como aferição.
Permissão de funcionário para permitir a baixa do abastecimento que foi gerado com o cartão de aferição como venda.

### O que é «Integrações» e como funciona?

Com Liberação (Contrato)
- Sled
- PostoAki
- Scanntech
- Carteira Digital
  - Picpay
  - Mercado Pago
- Target Conta Digital (TMPay)
- Integração Fidelidade CRM & Bônus
  - Charrua (Fidelidade)
- Xuliz
- MercaFacil - Gestão de Clientes
- Cancela de Estacionamento Sanvitron
  - Integração Sanvitron - Cadastro de IdProduto por Cliente
- FideliMax
- Meu Posto App
- PromoFlex
- ClubPetro (Meta e Fidelidade)
- Fidelicash (Desconto na Pista)
- Abrahão cardápio digital
- Ponto Cash
- Cibus
- 99 Abastece
- Gaspass
- Gas4US
- Apetrus
- Integração com o Ifood Mercado
  - Liberação do aplicativo webPosto - Somente para o time do webPosto-Comercial
- Super Troco
- PIX Sicredi
- PoshCash
- Xodó APP
- PontuaX - Siga Multiplicando
- Value4u
- ClubGas (Envio de Informações)
- ClubGas com webPostoPDV Fidelidade
- Integração com o Ze Delivery
- Como funciona o WP ID
- Integração RTI Gotas
- Hubii
Sem Liberação (Contrato)
- webPostoPDV Fidelidade
- Conecta
  - Aceite (Conecta)
  - Configurações (Conecta)
  - Vínculo de Produtos (Conecta)
  - Km de Vantagens (Conecta)
  - Abastece Aí Digitado (Conecta)
  - Abastece Aí QrCode (Conecta)
  - Pró-Frotas (Conecta)
  - Clube Vip (Conecta)
  - Jet Oil (Conecta)
  - Oferta é Sua (Conecta)
  - Resumo de Conferência (Conecta)
  - Conciliação KMV Abastece Aí (Conecta)
  - Relatórios (Conecta)
- Epay
- Petrobras (Vibra)
  - BR Mania
  - Motor de Promoções (BR Mania)
  - Premmia (BR Mania)
  - Premmia (Pista)
  - Premmia (Pontuação WebPostoPay)
  - Relatórios BR Mania
  - Vídeos resumidos de Promoções e Premmia (BR Mania)
- Cofres
  - Integração de Cofres
- Ticketlog
- Ame Digital
- Troca de arquivos com o Lubrax + System (Inforlub) e CheckApp
- Integração com Duchas
- Shell (Raízen)
  - Selcon
  - Shell Box (Loja)
  - Shell Box (Pista)
- Integração com o Baratão Combustíveis
- Sem Parar
  - Validar comunicação SemParar
- CRM ROCK com webPostoPDV Fidelidade
- SouTag
- Trocopay (Rodobank)


## WP PDV > Integrações (WP PDV)

### Como funciona a integração «Com Liberação (Contrato)» com o webPosto?

- Sled
- PostoAki
- Scanntech
- Carteira Digital
- Target Conta Digital (TMPay)
- Integração Fidelidade CRM & Bônus
- Xuliz
- MercaFacil - Gestão de Clientes
- Cancela de Estacionamento Sanvitron
- FideliMax
- Meu Posto App
- PromoFlex
- ClubPetro (Meta e Fidelidade)
- Fidelicash (Desconto na Pista)
- Abrahão cardápio digital
- Ponto Cash
- Cibus
- 99 Abastece
- Gaspass
- Gas4US
- Apetrus
- Integração com o Ifood Mercado
- Super Troco
- PIX Sicredi
- PoshCash
- Xodó APP
- PontuaX - Siga Multiplicando
- Value4u
- ClubGas (Envio de Informações)
- ClubGas com webPostoPDV Fidelidade
- Integração com o Ze Delivery
- Como funciona o WP ID
- Integração RTI Gotas
- Hubii

### Como funciona a integração «Sled» com o webPosto?

O Sled saque, transforma nosso PDV em um caixa eletrônico 24hs, aceitando os cartõesPicPay, Nubank e Banco Original.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como funciona «Configurando o Sled - Saque simples» em «Sled»?

[PDV-Permite Saque TEF com o Valor] = SIM
Habilitar na SiTef no modulo CardSe a opção de Troco Simples Chave no arquivo C:\Quality\Interface\CliSiTef.ini
[SaqueDebito] Texto1=Saque Troco Simples Rede1=271

### Como funciona «Utilizar o Saque» em «Sled»?

Basta ir ao Menu de Lançamentos-[F3] e selecionar Saque Débito-[Ctrl] +[D]
Selecione o tipo Saque Troco Simples
Forneça o Valor É necessário dinheiro no Caixa para realizar a transação.
O cliente irá inserir o cartão na leitora para concluir o saque.
Para visualizar os Saques vá em Movimentações do Turno, na aba Troca Valores.

### Como funciona a integração «PostoAki» com o webPosto?

O PostoAki é um aplicativo de fidelidade destinado a postos e redes de combustíveis. Através da API do PostoAki, é viável efetuar vendas integradas com os aplicativos desenvolvidos pela plataforma. Isso possibilita a aplicação de descontos nos produtos/serviços disponibilizados pelo posto e pela conveniência, com o intuito de promover a fidelização e estabelecer uma comunicação inovadora com os clientes.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como configurar «PostoAki»?

[PDV-PostoAki URL para requisição] (obrigatório) [PDV-PostoAki Token] (obrigatório) [PDV-PostoAki Usuário] [PDV-PostoAki Senha]
Informações fornecidas pelo PostoAki:
[PDV-PostoAki URL para Requisição]* [PDV-PostoAki Token]
A chave de configuração PDV-PostoAki URL para Requisição deve ser solicitada diretamente ao PostoAki. Se necessário, contate pelo WhatsApp: +55 62 8295-3197. A integração não funcionará no Pay se a URL não incluir http://.

### Como funciona «Fluxo de venda no webpostoPDV» em «PostoAki»?

No momento de registrar o abastecimento, é necessário selecionar a opção "Fidelidade", em seguida escolher o programa de fidelidade PostoAki e inserir o código disponibilizado pelo aplicativo. Após a inserção do código, o desconto será aplicado automaticamente, permitindo, então, a escolha da forma de pagamento para concluir o processo.
https://youtu.be/FgHUqSJR7Mc
O postoAki aplicará os descontos tanto em combustíveis quanto nos demais itens vinculados a venda

### Como funciona «Fluxo de venda no webpostoPay» em «PostoAki»?

Ao finalizar a venda no sistema WebPostoPay, será exibida a opção de selecionar o programa de fidelidade "PostoAki". Após selecionar essa opção, será possível inserir o código gerado pelo aplicativo. Uma vez inserido o código corretamente, o desconto será aplicado automaticamente, e a venda poderá ser concluída com a forma de pagamento desejada.
Vysor_byCUxxRLMn.mp4

### Como funciona a integração «Scanntech» com o webPosto?

O Scanntech: Clube de Promos é uma solução on-line que conecta varejistas e fabricantes para negociar, executar e gerir ações de sell-out e visibilidade em loja. No PDV, os produtos ativados no Clube de Promos exibem o valor do reembolso ao estabelecimento e o desconto para o consumidor final. O cliente recebe o desconto diretamente na compra como incentivo da indústria, e a Scanntech reembolsa o desconto ao estabelecimento com depósito em conta em até 15 dias, conforme as regras da campanha.

### Como funciona «Liberação do Contrato» em «Scanntech»?

ATENÇÃO! Para usar a integração Scanntech, entre em contato com o setor comercial para liberar o contrato.

### Como configurar «Scanntech»?

Caminho: Administração > Integrações > Scanntech
- Após a liberação do contrato, informe:
1. Empresa Scanntech (código fornecido pela Scanntech)
2. Filial (código fornecido pela Scanntech)

### Como funciona «Cadastro de Código de Barras» em «Scanntech»?

Para usar o Scanntech com o sistema webPosto, o produto cadastrado deve ter código de barras vinculado.
Priorize cadastrar os códigos de barras dos produtos selecionados na plataforma Scanntech e ativos na promoção.
Caminho: Cadastro > Produtos > selecione o Produto > código de Barras.

### Como funciona «Instalação dos Serviços» em «Scanntech»?

Para instalar o serviço webPosto-Scanntech, atualize o PDV e todos os serviços no servidor.
Aprenda a baixar os serviços no link: Serviço de Automação
Ao baixar o instalador dos Serviços:
1. Marque o serviço webPostoScanntech.
2. Clique em [Instalar]
3. Sempre que aparecer esta tela abaixo, clique em [Ignorar]
4. Pronto, clique em [Concluir]
Observação: Instalar o serviço que consta no pacote de serviços da instalação da versão do PDV da versão 25.07 ou acima

### Como funciona «Configurador Integração» em «Scanntech»?

Após baixar o serviço Scanntech:
1. Abra o Configurador (aparece ao concluir a instalação do setup dos serviços)
2. Clique em [Instalar Serviço]
3. Após instalar, clique em [Iniciar Serviço].
Se a base onde o serviço de envio de vendas será instalado for antiga e tiver muitos dados, execute o comando abaixo no Banco Local com a data de instalação do serviço.
Observação: substitua o XXXXX no campo “scn_cd_id_empresa" pelo código da empresa (obtenha com a Scanntech)
Exemplo: implantação do Serviço Scanntech em 28/04/2025
update empresa set scn_cd_id_empresa = 'XXXXX', scn_cd_id_filial = '1', scn_ts_ultimo_envio = '28/04/2025 08:00:00', scn_tm_hora_envio = '08:00:00'; update pedido set ven_bl_enviado_scanntech = TRUE where dtfiscal < '28/04/2025'; update fechacaixa f set cai_bl_enviado_scanntech = TRUE where f.dtmov < '28/04/2025';

### Como funciona «Scanntech no PDV» em «Scanntech»?

Depois de configurar a integração, o PDV estará pronto para usar a Scanntech.
Ao finalizar a venda, conforme demonstrado no vídeo abaixo, os produtos ativados pelo cliente no Clube de Promos (selecionados pelo cliente na plataforma Scanntech) exibirão:
- o valor do reembolso ao estabelecimento; e
- o desconto para o consumidor final.
No PDV:
- O cliente recebe o desconto diretamente na compra.
- Esse valor é um incentivo da indústria via Clube de Promos / Scanntech.
- Após a venda ser validada, a Scanntech reembolsa o desconto ao estabelecimento, com depósito em conta em até 15 dias, conforme as regras da campanha.
https://youtu.be/JDhhkY8woQ8

### Como funciona a integração «Picpay» com o webPosto?

Integração do webPosto com PicPay, permitindo pagamento e recebimento.
Atenção!
Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como funciona «Gerar token» em «Picpay»?

Acesse o cadastro do cliente no site do PicPay, por meio do deste link. Após acessar o portal, capture o token necessário para a configuração no PDV.
Pode ser possível que os tokens não estejam gerados, assim será necessário clicar no botão gerar token.

### Como funciona «Configurando o webPostoPDV - (Dados para acesso às APIs do PicPay)» em «Picpay»?

A configuração do PDV é feita no retaguarda, basta acessar o menu Cadastro > PDV, na aba configuração, configurar as seguintes chaves:
[PicPay - Utiliza integração PicPay] = SIM
[PicPay - Token] =TOKEN GERADO ANTERIORMENTE
PIC_PAY_CLIENT_ID = afbc7685-f113-415e-9e7e-eb05def1a02d
PIC_PAY_CLIENT_SECRET = pryxbzNIPWJaFkEPUdJZXIPqninIRlCH
PIC_PAY_API_KEY = oFdXD0PkrQIdv9ZVe67AiPodV7KgK40z
PIC_PAY_ATIVO = SIM PICPAY-PRIVATE KEY: Esse campo deve ser preenchido com a "Chave Privada para Assinatura HMAC " (Esta chave deve ser obtida pelo cliente junto ao Picpay)

### Como funciona «Cadastro de Administradora» em «Picpay»?

É necessário cadastrar uma administradora de cartão, marcando a opção [Administradora PDV Móvel] e selecionando a opção [PICPAY]

### Como funciona a integração «Mercado Pago» com o webPosto?

Integração que permite pagamento e recebimento pelo Mercado Pago no webPostoPDV.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como funciona «Capturando Token» em «Mercado Pago»?

O primeiro passo é acessar o cadastro do cliente no site do Mercado Pago e criar lojas e caixas. Cada ponto de venda (PDV) no Retaguarda requer um caixa no Mercado Pago. Não é possível vincular mais de um PDV a apenas um caixa cadastrado no site. Acesse o site do Mercado Pago através do link: http://www.mercadopago.com.br/.
O nome do Caixa deve ser o mesmo número da Referência do PDV com 3 dígitos.
É necessário anotar o nome do caixa escolhido no cadastro do Mercado Pago, que vai ser utilizado na configuração do webPostoPDV. Por uma questão de integração é obrigatório colocar o nome do caixa com caracteres numéricos. Para capturar o Access token e configurarmos no PDV será necessário acessar o link https://www.mercadopago.com.br/profile
Pode ser possível que os tokens não estejam gerados, assim será necessário clicar no botão Renovar credenciais.

### Como funciona «Configurando o webPostoPDV» em «Mercado Pago»?

A configuração do PDV é feita no retaguarda, basta acessar o menu Cadastro> PDV, na aba configurações, configurar as seguintes chaves:
[MercadoPago - Utiliza integração MercadoPago] = SIM [MercadoPago - Utiliza PIX ] = SIM [MercadoPago - Nome do caixa] = Inserir o nome do caixa cadastrado no mercado pago [MercadoPago - Código do caixa] = Inserir o código do caixa cadastrado no mercado pago [MercadoPago - Código da Loja] = Inserir o código da loja cadastrada no mercado pago [MercadoPago - Token de integração] = Inserir o [Token de integração]/[Access token]
As demais chaves serão preenchidas automaticamente na primeira vez que for efetuar uma venda via Mercado Pago.

### Como funciona «Cadastro de Administradora» em «Mercado Pago»?

É necessário cadastrar uma administradora de cartão, marcando a opção 'Administradora PDV Móvel' e selecionando a opção [MERCADOPAGO]

### Como funciona a integração «Target Conta Digital (TMPay)» com o webPosto?

A TARGET tem uma solução para controle de despesas, recebimento e pagamento de frete e vale pedágio (Visa Cargo), transferências, extrato completo entre outros recursos.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como configurar «Target Conta Digital (TMPay)»?

[TMPay-Usuário Estabelecimento]
[TMPay-Senha Estabelecimento]
Estas informações são obtidas com os integradores da Target.

### Como configurar «Target Conta Digital (TMPay)» (Configuração no Banco Local)?

Também é necessário preencher o campo [PRO_DS_IDENTIFICADOR_TMPAY] na tabela de Produtos no banco local com as informações correspondentes abaixo.
- GNV: GASNV
- ETANOL: ETNAD
- DIESEL: DSLCM
- GASOLINA ADITIVADA: GSLPR

### Como funciona «Cadastro de Administradoras» em «Target Conta Digital (TMPay)»?

Será necessário configurar uma Administradora para cada fluxo do PDV, e inserir a Administradora PDV móvel no campo conforme abaixo. Caso tenha alguma dúvida de como cadastrar Administradora.

### Como funciona «Ordem de Abastecimento» em «Target Conta Digital (TMPay)»?

No Menu Consultas [F5] clique em [TMPay/Ordem] Abastecimento pressione [CTRL] + [Y], depois insira o número da Ordem/Localizador conforme o vídeo abaixo.

### Como funciona «Fechamento da venda» em «Target Conta Digital (TMPay)»?

No Fechamento da Venda selecione a opção “ Fidelidade ”, depois a opção TMPayOrdemAbastecimento , após isso digite a ordem e o Token de Abastecimento. Pronto!

### Como funciona «QRCode via aplicativo» em «Target Conta Digital (TMPay)»?

Gerar QRCode no PDV
Efetuar pagamento via Aplicativo (Target Conta Digital)

### Como funciona a integração «Integração Fidelidade CRM & Bônus» com o webPosto?

Atenção!
Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração

### Como configurar «Integração Fidelidade CRM & Bônus»?

Para integrar a Fidelidade CRM & Bonus com o sistema webPostoPDV, é essencial realizar a configuração do PDV específica (configpista).

### Como configurar «Integração Fidelidade CRM & Bônus» (Chaves de Configuração do PDV)?

[CRM Bônus - Permite utilizar bônus para produtos com preço especial] = SIM [CRM Bônus - Código loja] = informação disponibilizada pela CRM [CRM Bônus - Código empresa] = informação disponibilizada pela CRM

### Como funciona «Efetuando a Venda para ganhar CashBack» em «Integração Fidelidade CRM & Bônus»?

No momento que é pressionado [F10] para seguir na tela de formas de pagamento, o sistema solicita o número do celular do cliente para receber a pontuação no CRM & Bônus.
Após informar o número do celular o cliente receberá um SMS com o número do PIN. Esse número o cliente informa ao operador do PDV para validar a operação.
No final da venda, abre uma tela informando a pontuação que o cliente obteve nessa venda.
Venda no PDV com Integração CRM & Bonus.mp4

### Como funciona «Aplicando desconto de CashBack na venda» em «Integração Fidelidade CRM & Bônus»?

CRM & Bonus - Utilizando Cashback como desconto na venda.mp4

### Como funciona a integração «Charrua (Fidelidade)» com o webPosto?

Charrua é um aplicativo de fidelidade que permite aos clientes aplicar descontos em suas compras, tornando as vendas mais acessíveis e fortalecendo o relacionamento entre consumidores e empresas.
Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como funciona «Cadastro» em «Charrua (Fidelidade)»?

Para a utilização é necessário preencher os campos de usuário e senha em Integrações na aba “Charrua”:
Botão de carga full vai integrar os produtos e prazos do posto com o charrua

### Como funciona «Chaves de PDV» em «Charrua (Fidelidade)»?

Para a utilização necessário preencher as chaves PDV: [URL CHARRUA] https://public.charrua.com.br/ [Usar CHARRUA] SIM

### Como funciona a integração «Xuliz» com o webPosto?

Xuliz é um meio de pagamento, com Cashback, integrado ao PDV, permitindo fidelizar o cliente e facilitar a vida dele. Para mais informações acesse o site https://xuliz.com.br.

### Como configurar «Xuliz»?

Para funcionar a Xuliz junto ao sistema webPostoPDV é necessário fazer a seguinte configuração de PDV (configpista).

### Como configurar «Xuliz» (Chaves de Configuração do PDV)?

[Xuliz-ID ESTABELECIMENTO] = Fornecido pela Xuliz [Xuliz-Utiliza integração XULIZ] = SIM [Xuliz - Token] = Fornecido pela Xuliz [Xuliz- ID EMPRESA] = Fornecido pela Xuliz

### Como funciona «Funcionamento no webPostoPDV» em «Xuliz»?

Após a conclusão de todas as configurações, a opção será exibida no PDV, na seção de meios de pagamento, como 'Fidelidade - F'

### Como funciona a integração «MercaFacil - Gestão de Clientes» com o webPosto?

A MercaFacil é uma plataforma de gestão de clientes, que pela API é realizada a integração de Vendas, cadastros de Produtos e cadastros de Funcionários, onde é possível realizar descontos, utilizar vouchers entre outros recursos fornecidos pela MercaFacil.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como funciona «Solicitação das Chaves» em «MercaFacil - Gestão de Clientes»?

Primeiramente, é necessário contratar os serviços da MercaFacil entrando em contato com o time de implantação da própria MercaFacil pelo link https://materiais.mercafacil.com/saiba-mais.

### Como configurar «MercaFacil - Gestão de Clientes»?

1. Após a liberação do contrato, entrar em Administração > Integrações > Token Integração > Merca Facil, preencher com o Token fornecido pela MercaFacil e depois clicar em Salvar:

### Como funciona «Configurando o webPostoPDV» em «MercaFacil - Gestão de Clientes»?

A configuração do PDV é feita no retaguarda, basta acessar o menu Cadastro> PDV, na aba configurações, configurar as seguintes chaves:
[MercaFacil - Senha] = Inserir o Usuário de acesso à MercaFacil; [MercaFacil - Usuário] = Inserir a Senha de acesso à MercaFacil; [MercaFacil - Token] = Inserir o Token de integração/Accesstoken;

### Como funciona «Rotina de Integração com a MercaFacil» em «MercaFacil - Gestão de Clientes»?

- Envio de Produtos:
O envio do cadastro de Produtos ocorre todos os dias as 22:00 horas, na primeira vez enviando todos os Produtos que contenham um código de barras e nos dias subsequentes reenviando apenas aqueles que sofreram alguma alteração após o último envio.
- Envio de Funcionários:
O envio do cadastro de Funcionários ocorre todos os dias as 22:00 horas, na primeira vez enviando todos os Funcionários e nos dias subsequentes reenviando apenas aqueles que sofreram alguma alteração após o último envio.
- Envio de Vendas:
O envio de Vendas é realizado em tempo real pelo PDV e caso ocorra algum problema de conexão, é enviado pelo serviço webPostoMercaFacilIntegracao.

### Como funciona «Efetuando uma venda no PDV» em «MercaFacil - Gestão de Clientes»?

1. Após realizado todas as etapas de configuração e envio de cadastros, no fechamento de venda pelo PDV será aberto uma tela para informar ou não um CPF/CNPJ que esteja cadastrado ou não na MercaFacil.
2. Informando um CPF/CNPJ cadastrado na base da MercaFacil, será exibido uma mensagem de “bem vindo ao clube” e prosseguido para a tela de prazos, aplicando os valores de desconto, voucher e outros configurados na MercaFacil.
3. Caso o CPF/CNPJ não esteja cadastrado na base da MercaFacil, será solicitado que seja informado o número de celular para poder realizar o pré-cadastro na MercaFacil e poder participar do clube.
4. Se não informado o CPF/CNPJ na primeira tela exibida, será retornada outra tela informando que aquela venda está apta a receber desconto, e solicitando novamente que seja informado um CPF/CNPJ, não informando será apenas aberta a tela de prazos com os valores do produto sem o desconto. Informando um CPF/CNPJ poderá ser realizado o fluxo descrito nos itens 2 ou 3, dependendo da situação.
5. Identificando um cliente cadastrado no webPosto Retaguarda, será perguntado ao usuário se deseja reutilizar o CPF/CNPJ cadastrado no cliente para utilizar os benefícios da MercaFacil. Ao aceitar reutilizar, será exibido a mensagem de “bem vindo ao clube” e será aplicado os valores de desconto ou voucher conforme configurado na MercaFacil. Se não aceitar reutilizar, será realizado o fluxo descrito nos itens 2, 3 ou 4 dependendo da situação.

### Como funciona a integração «Cancela de Estacionamento Sanvitron» com o webPosto?

Integração com as Cancelas Sanvitron, para o controle e automação do estacionamento. Mais informações em https://www.sanvitron.com.br/.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como configurar «Cancela de Estacionamento Sanvitron»?

[CANCELA - URL para requisição] = IP do Servidor local da aplicação Sanvitron [CANCELA - Código do produto da venda RPS] = Código do produto tipo Serviço configurado para utilizar na venda, similar ao couvert do restaurante e à comissão. [CANCELA - Chave de acesso ] = Fornecido pela Sanvitron [CANCELA - Código ID da garagem ] = Fornecido pela Sanvitron [CANCELA - Código produto informado pela Sanvitron ] = Fornecido pela Sanvitron [CANCELA - Usuário ] = Fornecido pela Sanvitron [CANCELA - Consulta últimos dias para pagamento do Ticket ]= Quantidade de dias para realização da consulta de acúmulo de litros. [PDV-RPS habilitado] = SIM
É necessário cadastrar um produto Tipo Serviço para ser utilizado ao dar baixa no Estacionamento e inserir o código do produto na venda [CANCELA - Código do produto da venda RPS].

### Como funciona «Funcionamento no PDV» em «Cancela de Estacionamento Sanvitron»?

Realizada as configurações será liberado o uso da funcionalidade gerar ticket e pagar pelo PDV, sendo acessado no menu de lançamentos [F3].
Ao gerar ticket é necessário informar a placa do veiculo, e será impresso um ticket de estacionamento com o código, que é utilizado ao dar baixa no estacionamento.
Ao pagar o ticket é necessário informar a placa e o código do ticket impresso.
Ao finalizar um venda de abastecimento, é feito a pergunta se deseja gerar o ticket de abastecimento ou não. Toda venda que tem placa identificada e essa placa é utilizada para acumular minutos bônus/descontos no estacionamento com base nos últimos abastecimentos dos dias configurados na chave [CANCELA - Consulta últimos dias para pagamento do Ticket ]

### Como funciona a integração «Integração Sanvitron - Cadastro de IdProduto por Cliente» com o webPosto?

Objetivo: permitir que cada cliente tenha um IdProduto próprio na integração com a cancela Sanvitron. Na Sanvitron, o idproduto define a regra de preço do estacionamento. Antes, o sistema só permitia uma regra única para todos, configurada no ConfigPista (grupo CANCELA, em Cadastros > PDV > Configuração).
Quando utilizar: quando um cliente (frota, convênio, parceiro) tem uma precificação especial na Sanvitron diferente da regra geral do posto.
Benefícios:
- Regras de preço individuais por cliente, sem depender de um único código para todos.
- Inclusão de vários clientes de uma vez, com o mesmo IdProduto.
- Alteração e exclusão em lote dos vínculos.
- Bloqueio de cliente duplicado, garantindo um único IdProduto por cliente.
Pré-requisitos:
- Retaguarda webPosto na versão RET-26.12.1 ou superior.
- Integração com a cancela Sanvitron contratada e configurada (veja a página pai Cancela de Estacionamento Sanvitron).
- Clientes já cadastrados em Cadastros > Clientes.
- IdProduto de cada regra informado pela Sanvitron.

### Como acessar «Integração Sanvitron - Cadastro de IdProduto por Cliente»?

Retaguarda webPosto > Administração > Integrações > aba Sanvitron

### Qual é o resumo rápido para usar «Integração Sanvitron - Cadastro de IdProduto por Cliente»?

Fluxo: Administração > Integrações > aba Sanvitron > pesquisar cliente(s) > informar Id Produto > Inserir > Salvar
- 1: Ação: Acessar Administração > Integrações e abrir a aba Sanvitron; Resultado: O grid com os clientes já vinculados é exibido
- 2: Ação: Clicar em ... no campo Cliente; Resultado: A tela Pesquisa de Clientes é aberta
- 3: Ação: Marcar um ou mais clientes e clicar em Confirmar; Resultado: Os clientes ficam no campo Cliente
- 4: Ação: Informar o Id Produto e clicar em Inserir; Resultado: Os clientes entram no grid com o IdProduto informado
- 5: Ação: Clicar em Salvar (canto inferior direito); Resultado: Os vínculos são gravados

### Como funciona «Passo 1 – Acessar Integrações» em «Integração Sanvitron - Cadastro de IdProduto por Cliente»?

No Retaguarda, clique no menu Administração e depois no ícone Integrações.
Print da tela:

### Como funciona «Passo 2 – Abrir a aba Sanvitron» em «Integração Sanvitron - Cadastro de IdProduto por Cliente»?

Clique na aba Sanvitron. A tela mostra os campos Cliente e Id Produto, o botão Inserir e o grid com as colunas seleção, Cliente, Id Produto e Excluir (lixeira). Abaixo do grid ficam os botões Excluir, Alterar Selecionados e Fechar.
Print da tela:

### Como funciona «Passo 3 – Pesquisar os clientes» em «Integração Sanvitron - Cadastro de IdProduto por Cliente»?

Clique no botão ... ao lado do campo Cliente. Na tela Pesquisa de Clientes, use os filtros (Campos de Pesquisa, Pesquisa, Grupo de Clientes, UF, Tipo de Pessoa e Status) e clique na lupa.
Print da tela:

### Como funciona «Passo 4 – Selecionar e confirmar» em «Integração Sanvitron - Cadastro de IdProduto por Cliente»?

Marque um ou mais clientes na lista (o total aparece em Quantidade Selecionada) e clique em Confirmar. Use Manter seleção se quiser fazer novas pesquisas sem perder os clientes já marcados.
Print da tela:

### Como funciona «Passo 5 – Informar o Id Produto e inserir» em «Integração Sanvitron - Cadastro de IdProduto por Cliente»?

No campo Id Produto, informe o código fornecido pela Sanvitron e clique em Inserir. Todos os clientes selecionados entram no grid com esse IdProduto.
Print da tela:

### Como funciona a integração «FideliMax» com o webPosto?

A FideliMax é uma plataforma de fidelização de clientes que permite o acúmulo de pontos através da API, os quais podem ser posteriormente trocados por cashback e/ou prêmios.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como funciona «Solicitação das Chaves» em «FideliMax»?

Primeiramente, é necessário contratar os serviços da FideliMax que pode ser realizado pelo próprio site deles https://www.fidelimax.com.br.

### Como funciona «Configurando o webPostoPDV» em «FideliMax»?

A configuração do PDV é feita no retaguarda, basta acessar o menu Cadastro> PDV, na aba configurações e configurar as seguintes chaves:
[PDV-FideliMax Tipo Fidelidade(1-CPF/CNPJ - 2-Telefone)] = Definir qual será utilizado para registar a fidelidade;
[PDV-FideliMax Token] = Inserir o Token de integração/Acesstoken;

### Como funciona «Rotina de Integração com a FideliMax» em «FideliMax»?

- Cadastro de Clientes:
Cadastro de Cliente pode ser realizado pela própria plataforma da fidelimax na opção de Consumidores>Cadastrar Consumidor, ou pelo PDV.
- Resgate de Prêmio:
O resgate de prêmios é realizado pelo cliente no ato da venda no PDV ou pode ser realizado também pela plataforma da fidelimax.
- Resgate de Cashback:
O resgate de Cashback é realizado pelo cliente no ato da venda no PDV ou pode ser realizado também pela plataforma da fidelimax.
- Pontuação:
Toda compra realizada pelo cliente, quando identificado, é gerado uma pontuação que é enviada para a Fidelimax e fica registrado para aquele cliente, podendo ser utilizado da forma que preferir.

### Como funciona «Operações no PDV» em «FideliMax»?

1. Após realizado todas as etapas de configuração tanto por parte do Retaguarda e por parte da plataforma da Fidelimax, ao realizar uma venda para um cliente não identificado (Consumidor Final), será exibido a tela para informar um CPF/CNPJ ou Telefone. Com a identificação já presente no sistema da Fidelimax, a pontuação será gerada ao finalizar a venda.
2. Após informar o CPF/CNPJ ou Telefone e não tiver cadastrado na Fidelimax, será aberto a tela de Cadastro de Cliente, já com a informação inserida na tela anterior preenchida, para realizar o cadastro do cliente na fidelimax e poder acumular pontos.
3. Identificando um cliente no PDV pelo F12, será aberto a tela de CPF/CNPJ ou Telefone já preenchido conforme o cadastro do cliente, tendo esse cadastro presente na plataforma da Fidelimax, ao finalizar a venda será acumulado os pontos para o cliente. Não tendo o cadastro na plataforma, será aberto a tela de cadastro.
Obs.: Consulta da imagem a seguir foi realizada na plataforma da Fidelimax.
4. Após os processos de identificação/cadastro de Cliente na plataforma da Fidelimax, é aberto a tela com os dados do cliente, informando o Saldo, pontos eu vão expirar, quantidade de Cashback e os prêmios disponíveis para resgate.
5. Na tela de Dados, se o cliente tiver saldo suficiente, pode realizar o resgate de algum Prêmio, podendo ser conferido o histórico de resgates ou no histórico do consumidor na plataforma da Fidelimax.
Obs.: Consulta das imagens a seguir foi realizada na plataforma da Fidelimax.
6. Se o cliente preferir e tiver habilitado na plataforma, pela tela de Dados, pode realizar o resgate de Cashback, que será utilizado na venda e pode ser verificado pelo histórico do consumidor na plataforma da Fidelimax.

### Como funciona a integração «Meu Posto App» com o webPosto?

Integração com app, possibilitando o CashBack para o cliente.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como configurar «Meu Posto App»?

Em Cadastros>PDV>Configuração, busque pelas chaves [MEUPOSTOAPP]
- [MeuPostoApp-ID Filial] - Os clientes poderão consumir o e-cash ganho no abastecimento em outros postos conveniados.
- [MeuPostoApp-Utiliza integração MeuPostoApp] - A chave deve ser configurada como 'SIM' caso o PDV utilize os recursos do Meu Posto App.
- [MeuPostoApp-Token] - Código do estabelecimento fornecido pela equipe do Meu Posto App.
- [MeuPostoApp-Solicitar QrCode para pontuar] - Ao fim de cada venda o WebpostoPDV irá solicitar a leitura do QRCode do cliente para pontuar a venda.
1 - Configure as chaves [CASHBACK]
- [PDV-Permite Lançar CashBack Manual] - Permite digitar o código do cliente Meu Posto App manualmente;
- [PDV-Permite Pagamento com CashBack] - Habilita a forma de pagamento 'CashBack' para recebimento das vendas;
- [PDV-Utiliza campanha de Cashback] - Habilita ou não campanha de Cashback relacionado ao webPosto Promo;
- [PDV-Invalidar Qrcode CashBack no final da venda.] - Marcar como NÃO pois precisamos de gerar o QrCode para esta integração.
- [PDV - Gerar CashBack para produtos em promoção] - Opção para gerar cashback de produtos com promoção ou não;
2 - Configure no Prazo ‘CashBack para sistema de fidelidade’
3 - Configure um ‘Plano de Contas’ em Despesas com Cashback em Transações Financeiras.

### Como funciona «Gerando crédito em CashBack» em «Meu Posto App»?

Com o PDV devidamente configurado, ao fim de cada venda o PDV irá exibir a janela para que o QRCode do cliente seja lido ou que seu código seja digitado manualmente.

### Como funciona «Utilizando o CashBack como forma de pagamento da venda» em «Meu Posto App»?

Na tela de recebimentos, o usuário deve utilizar o recurso de CashBack, CashBack- [Z]>MeuPostoAppe ler inserir o código do cliente, por leitura do QRCode ou manualmente.

### Como funciona a integração «PromoFlex» com o webPosto?

O PromoFlex é um aplicativo que permite aos usuários resgatar e acumular pontos para obter descontos, vouchers e CashBack, promovendo a fidelização do cliente.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
A ferramenta não irá funcionar para Windows 7 pois não há suporte para API.

### Como configurar «PromoFlex»?

O PDV exige que seja configurado as seguintes chaves
[PDV - PromoFlex Empresa] = Código empresa (será o CNPJ da filial - somente números) [PDV - PromoFlex Token] = Token da integração (fornecido pela PromoFlex) [Pay - Permite utilizar PromoFlex] = SIM
[PDV] Promoflex ‘valorDescontoTotal’ soma cashback e desconto] = SIM
O desconto total do Promoflex já inclui o cashback. Ou seja, não são dois descontos separados.
Para isso, a chave:[PDV] Promoflex ‘valorDescontoTotal’ soma cashback e desconto] deve ser marcada como SIM.
A equipe do PromoFlex disponibiliza os valores das chaves, sendo essencial obter o contrato de integração para as chaves configuradas. Para isso, é necessário entrar em contato com a equipe comercial.
No Retaguarda é necessário configurar Token de integração fornecido pela PromoFlex em: Administração > Integrações > [Aba] Token Integração > [Campo] PromoFlex Esse Token é o mesmo token utilizado na chave de configuração do PDV: [ PDV - PromoFlex Token ]
Ao ativar as chaves com o setor comercial da Quality, o envio dos produtos do webPosto para o PromoFlex será feito diariamente no horário de 15:00 até 16:30.
Caso o produto nao esteja no portal da promoflex, altera o produto no webPosto e aguarde a rotina de integração.

### Como funciona «Resgate de desconto» em «PromoFlex»?

Dentro do aplicativo PromoFlex, siga os seguintes passos para gerar o código de resgate.
No momento do fechamento da venda em “Fidelidade” selecione a opção “PromoFlex” e informe o código gerado. O processo de resgate serve tanto para CashBack como para Voucher.

### Como funciona «webPostoPay» em «PromoFlex»?

No Pay será exibido duas formas de pagamento do PromoFlex, o comum que é apenas para desconto de voucher e Cashback e o resgate que é para resgate de produtos.

### Como funciona a integração «ClubPetro (Meta e Fidelidade)» com o webPosto?

Esta página visa orientar sobre a configuração das integrações ClubPetro Meta e ClubPetro Fidelidade junto ao webPosto.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como configurar «ClubPetro (Meta e Fidelidade)»?

O primeiro passo é configurar o Token em Administração > Integrações > Token Integração > ClubPetro Meta,este Token é obtido com a ClubPetro.
Essa configuração abaixo não serve para pontuação de clientes, é somente para enviar vendas para o painel de metas da ClubPetro.

### O que é o Serviço ClubPetro?

O Serviço ClubPetro é uma integração automática que conecta o sistema webPostoPDV ao programa de fidelidade e gestão de metas da ClubPetro. Ele roda em segundo plano e realiza envios periódicos sem necessidade de intervenção manual.

### Como funciona «Instalação do Serviço» em «ClubPetro (Meta e Fidelidade)»?

Baixe o instalador do PDV em PDV / Versoes / webPostoPDV no FTP https://arquivo.qualityautomacao.com.br/. Selecione a opção Serviço ClubPetro e prossiga com a instalação.
Após salvar a conexão com o Banco de Dados, o sistema do serviço irá fechar.
O Próximo passo será Instalar Serviço, e em seguida Iniciar Serviço:
Após configuração e instalação, as vendas serão enviadas para a ClubPetro, não é necessário nenhum tipo de configuração adicional.
O serviço só enviará as vendas da data e hora após a instalação. Vendas antigas não serão enviadas.

### Como funciona «ClubPetro Fidelidade» em «ClubPetro (Meta e Fidelidade)»?

Na V1 da API da Clubpetro opção “ Enviar Vendas Combustível ” deverá ser marcada para pontuar produtos de Pista (Combustívels e produtos Aditivos/lubrificantes), caso precise pontuar somente produtos de pista, não é necessário marcar esta opção.

### Como funciona «Versões do programa de Fidelidade» em «ClubPetro (Meta e Fidelidade)»?

O sistema suporta duas versões da API de fidelidade da ClubPetro:
- Versão 1 (padrão): utilizada quando o Client ID e Client Secret estão preenchidos normalmente.
- Versão 2 (V2): ativada quando o campo Client ID estiver preenchido com o valor V2. Nessa versão, o sistema envia informações adicionais como volume total de combustível abastecido.

### O que o serviço faz automaticamente?

O serviço executa 4 tarefas principais a cada ciclo:

### Como funciona «Envio de Vendas para Gestão de Metas» em «ClubPetro (Meta e Fidelidade)»?

Envia as vendas realizadas no PDV para o painel de gestão de metas da ClubPetro.
- Apenas vendas que possuem produtos de conveniência (não somente combustível) são enviadas.
- Vendas compostas apenas de abastecimento são ignoradas nesse processo.

### Como funciona a integração «Fidelicash (Desconto na Pista)» com o webPosto?

O Fidelicash é um programa de fidelidade da empresa ClubPetro, mais informações no link abaixo:
https://www.clubpetro.com/fidelicash
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
PARA ESSA INTEGRAÇÃO, NÃO PRECISAMOS DE TOKEN; SOMENTE É NECESSÁRIO QUE O TIME DO CLUBPETRO HABILITE O ENVIO DAS INFORMAÇÕES (CONHECIDO INTERNAMENTE POR ELES COMO DESCONTO NA PISTA).

### Como configurar «Fidelicash (Desconto na Pista)»?

Para o funcionamento do Fidelicash é necesário atualizar o Integra, o serviço webPostoClubPetroIntegração, webPostoPDV e webPostoLeituraAutomacao na 23.01.5.3 ou superior, verifique o manual Atualizador do WP PDV e Serviços para realizar a atualização.

### Como configurar «Fidelicash (Desconto na Pista)» (Chave de Configuração do PDV)?

Preencha a chave ClubPetro-Fidelicash com o valor “ SIM”, para aplicar o desconto e destacar as informações nos abastecimentos pendentes.
ClubPetro (Meta e Fidelidade)
Baixe o instalador do PDV em PDV / Versoes / webPostoPDV no FTP
https://arquivo.qualityautomacao.com.br/
Selecione a opção Serviço ClubPetro e prossiga com a instalação.
Após salvar a conexão com o Banco de Dados, o sistema do serviço irá fechar.
O Próximo passo será Instalar Serviço, e em seguida Iniciar Serviço:
Após configuração e instalação, as vendas serão enviadas para a ClubPetro, não é necessário nenhum tipo de configuração adicional.
O serviço só enviará as vendas da data e hora após a instalação. Vendas antigas não serão enviadas.

### Como funciona «ClubPetro Fidelidade» em «Fidelicash (Desconto na Pista)»?

Na V1 da API da Clubpetro opção “ Enviar Vendas Combustível ” deverá ser marcada para pontuar produtos de Pista (Combustívels e produtos Aditivos/lubrificantes), caso precise pontuar somente produtos de pista, não é necessário marcar esta opção.

### Como funciona a integração «Abrahão cardápio digital» com o webPosto?

Atenção!
Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
O que é?
O cardápio digital é uma ferramenta tecnológica recente que já está em utilização em diversos restaurantes no Brasil e no mundo. Esses estabelecimentos têm optado por usar dispositivos móveis para que seus clientes escolham suas bebidas e pratos com mais autonomia e flexibilidade, sem a necessidade de sair da mesa ou chamar um garçom.
O que faz a integração?
1- Retaguarda envia o cadastro de produtos para Abrahão automaticamente.
2- PDV recebe pedidos da Abrahão no módulo restaurante, com isso o fluxo de pedido cozinha é enviado ao criar a comanda com os itens configurados na impressora de disparo.

### Como configurar «Abrahão cardápio digital»?

1º É necessário utilizar um funcionário existente ou criar um novo funcionário para identificar no fluxo de abertura de comanda no Cardápio Abrahão.
Em seguida informe com 5 dígitos o funcionário na chave de pista do PDV “PDV - Funcionário da mesa Abrahão” conforme imagem abaixo. Assim todo pedido que chegar da Abrahão, irá vincular a esse funcionário (tanto a comanda como o item estarão com o nome do funcionário informado).
2º Configurar o Token fornecido pela Abrahão, em Administração > Integrações > Token Integração > Abrahão cardápio digital > Token conforme imagem abaixo.
Após configurar o token deverá aguardar o envio de produtos que ocorre no horário de 17:00 às 18:00 diariamente. Caso tenha informado o token após esse horário deverá aguardar o próximo envio.

### Como funciona «Funcionamento do Cardápio Abrahão.» em «Abrahão cardápio digital»?

A partir da versão de PDV 26.01.5.1.
Para o fluxo correto de abertura de comanda, inclusões de itens manuais, exclusões de itens manuais, cancelamento de comanda e fechamento da comanda (pagamento) deverá:
- O PDV módulo restaurante SEMPRE deverá ficar com o GRID aberto para que a API esteja em consultando a cada 60 segundos. Se o GRID estiver fechado mesmo configurado para uso do cardápio não funcionará corretamente;
- Os PDVs que irão interagir com o Cardápio Abrahão deverão possuir o funcionário identificado na chave de pista “PDV - Funcionário da mesa Abrahão”, ou seja, tanto o PDV que receberá as comanda enviadas do Cardápio Abrahão quanto o PDV que efetuará o pagamento (com GRID fechado) deverão estar configuradas;
- No cardápio Abrahão não será possível utilizar KIT com insumos variáveis devido a limitação de API, utilize kit com insumos fixos;
- Pagamentos das mesas deverão ser realizados somente pelo PDV;
- O cardápio Abrahão somente trabalha com controle de comandas;
- O webPostopay, webComanda, webPdvAndroid e webAutoatendimento ainda estão no processo de implementação;

### Como funciona a integração «Ponto Cash» com o webPosto?

Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
O Ponto Cash é um aplicativo de CashBack utilizado no seu posto como forma de pagamento. Mais informações no link https://pontocash.com.br/como-funciona/

### Como configurar «Ponto Cash»?

[PontoCash - Token] (Obrigatório) = {Fornecido pela Ponto Cash} [PDV - Utiliza fidelidade PontoCash] = SIM
Ficar atento as chaves de configuração
[PDV-Permite Lançar CashBack como Desconto] = NÃO [PDV-Permite informar o código de fidelidade no inicio da Venda] [PDV-Permite informar o código de fidelidade no final da Venda]

### Como configurar «Ponto Cash» (Configurações Do Serviço)?

Para a utilização do Ponto Cash é necessário instalar o serviço Ponto Cash disponibilizado no atualizador de serviços. Atualizador
Depois de instalado, selecione o Ícone do Ponto Cash criado na área de trabalho e configure a conexão e instale o serviço.
Configure o banco a ser utilizado pelo serviço, para que o mesmo possa ter acesso.
explorer_Kxwhvft6OT.mp4
Instale o serviço e inicie, fazendo a integração com o sistema Ponto Cash.

### Como funciona «Banco de dados» em «Ponto Cash»?

Feito as configurações o serviço do Ponto Cash ao realizar uma venda utilizando o CashBack o PDV irá utilizar as seguintes colunas da tabela Pedido: ven_cd_id_pontocash, ven_ds_codigo_unico_pontocash, ven_bl_enviado_pontocash ven_bl_enviado_cancelado_pontocash. Sendo respectivamente as duas ultimas referentes a venda, se foi enviada ao ponto Cash, e se foi cancelada

### Como funciona a integração «Cibus» com o webPosto?

O Cibus é um aplicativo de CashBack utilizado no seu posto como forma de pagamento. Para mais informações, acesse o link aqui.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
O serviço da Cibus permite acumular e resgatar CashBack exclusivamente em compras de Gasolina.

### Como configurar «Cibus»?

Para ativar a integração, é essencial preencher o token fornecido pela Cibus na seguinte localização: Administração > Integrações > Token Integração > Cibus.

### Como configurar «Cibus» (Configuração do serviço)?

Para realizar os envios de cancelamento e acúmulo, é essencial instalar o serviço de integração fornecido no atualizador.
Ao selecionar o serviço durante a instalação, um ícone será automaticamente criado na área de trabalho.
Acessando o ícone abrirá a tela de configuração em que será possível instalar o serviço
Depois disso, basta iniciar o serviço e tudo estará pronto.

### Como funciona a integração «99 Abastece» com o webPosto?

O 99 Abastece é uma integração do programa de fidelidade da 99 que permite aplicar descontos em abastecimentos realizados por motoristas parceiros da plataforma. A funcionalidade é indicada para postos credenciados que desejam operar com vouchers/códigos informados pelos motoristas no momento da venda, garantindo uma experiência padronizada no PDV e o registro correto da operação.

### Como funciona «Habilitando o Contrato» em «99 Abastece»?

O primeiro contato deve ser com a 99 POP da sua região, seguido pelo time comercial webPosto para liberar o contrato 99 POP.
Atenção! Para utilizar, é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
Atualizar o PDV, PAY e SERVIÇOS para a versão 26.06.5.3 ou acima

### Como funciona «Configurando o webPostoPDV» em «99 Abastece»?

O sistema preenche as chaves de integração do ConfigPista automaticamente, caso nao esteja preenchido, basta compiar a API-Key e Secret-Key abaixo.
[PDV - Utiliza Fidelidade 99POP] = Define se aquele PDV pode utilizar o 99 POP. Configure como SIM caso o PDV utilize a integração com a 99 POP; [PDV - 99 POP API-Key] = 0750b092d9b1159e5c1de46c44ef2111 [PDV - 99 POP Secret-Key] = 76cc4d732633efe1c0175c6758758fb7 [PDV - Permite Lançar CashBack como Desconto] = Define como o valor retornado pela API é utilizado. Configure como NÃO caso o PDV utilize a integração com a 99 POP;
Para otimizar a configuração do PDV em casos onde se faz necessário configurar múltiplos PDVs, você pode baixar esse arquivo CSV e importá-lo. Observação: para que a importação funcione corretamente, siga exatamente o layout abaixo
As chaves do PDV devem estar preenchidas conforme a imagem abaixo:

### Como funciona «Instalação do serviço NoveNove» em «99 Abastece»?

É necessário instalar e configurar o ‘Serviço NoveNove’, disponível no setup de instalação do PDV. Esse serviço é responsável por reprocessar automaticamente as vendas que não foram integradas corretamente ao portal da 99, garantindo integração das vendas.

### Como funciona «Local de instalação» em «99 Abastece»?

Execute o instalador SetupPDVServiços.
Na tela Selecione o Local de Destino, será apresentada a pasta onde os arquivos serão instalados.
Por padrão, o caminho apresentado é:
C:\Quality
Mantenha o diretório indicado e clique em Avançar.

### Como funciona «Pasta do Menu Iniciar» em «99 Abastece»?

Na etapa Selecionar a Pasta do Menu Iniciar, será apresentada a pasta utilizada para criação dos atalhos do programa.
Por padrão:
SetupPDVServiços
Mantenha a opção apresentada e clique em Avançar.

### Como funciona «Seleção do serviço» em «99 Abastece»?

Na tela Selecionar Tarefas Adicionais, serão apresentados os serviços disponíveis para instalação.
Localize e selecione:
Serviço NoveNove
Após selecionar o serviço, clique em Avançar.

### Como funciona «Confirmar a instalação» em «99 Abastece»?

Na tela Pronto pra Instalar, confira as informações apresentadas.
Deve constar:
Local de destino: C:\Quality Pasta do Menu Iniciar: SetupPDVServiços Atualizações selecionadas: Serviço NoveNove
Após a conferência, clique em Instalar.

### Como funciona a integração «Gaspass» com o webPosto?

Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### O que é «Gaspass»?

A Gaspass é uma plataforma web e mobile para descontos e consultas de preços dos postos de combustíveis. Através de voucher gerado em aplicativo próprio, ela permite que sejam concedidos descontos em vendas ou até mesmo a utilização do crédito do aplicativo para pagamento de venda de combustíveis no estabelecimento.

### Quais são os pré-requisitos de «Gaspass»?

Para utilizar a rotina de integração com a Gaspass, é necessário atender os seguintes requisitos:
1. Contrato comercial
2. Permissão de Desconto

### Como funciona «PDV» em «Gaspass»?

Acesso em “Fidelidade”.
Selecionando a “Fidelidade” desejada.
Utilização de Cupom/Código
Código de Utilização do Cartão
Obs: Controle do saldo disponível de pré-pago fica a cargo da Gaspass.

### Como funciona a integração «Gas4US» com o webPosto?

O GAS4US foi desenvolvido pela TX Fuel, empresa especializada em soluções tecnológicas para o setor de combustíveis. É uma plataforma web e mobile para descontos e consultas de preços em postos de combustíveis. Por meio de voucher gerado em aplicativo próprio, permite conceder descontos nas vendas ou usar o crédito do aplicativo para pagar combustíveis no estabelecimento.

### Quais são os pré-requisitos de «Gas4US»?

Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
1- Possuir aplicativo de pontuação e resgate de benefício:https://gas4us.com/home
2- Contrato Comercial;

### Como funciona «Integração» em «Gas4US»?

Como é o fluxo de funcionamento:
1- O posto define a estratégia de pontuação e Cashback, pode ser (Cashback, pontuação, Numero da Sorte).
2- Desconto somente no Combustível
3- Aplicativo gera um QRCode ou Código, para informar no PDV.
4- Cliente possui um portal para configurações.:
Obs.: O envio de produtos e preços serão feitos pelo Backend do Retaguarda.
Como conseguir os dados:
1- Cada posto da rede vai receber seu (id_aplicativo e identificador);
2- A (id do aplicativo) - Cliente recebe esse Código e depois cadastra no webPosto;
3- Token - Gerado no app do cliente final;
5- Identificador - Cliente recebe esse Código e depois cadastra no webPosto;
6- Senha do dia pode ser gerada em cada transação ou gerar 1x por dia;

### Como configurar «Gas4US»?

Em Administração > Integrações > Gas4us, configure o ID Aplicativo, o Identificador e a correspondência dos produtos (Gas4US x webPosto).

### Como funciona «Fluxo no webPostoPDV» em «Gas4US»?

Acesso em “Fidelidade - F”.
Selecione a opção “Gas4us”.
Utilização de Cupom/Código

### Como configurar «Gas4US» (Códigos para configurar no cadastro de produtos, no campo código externo)?

- Gasolina Comum: 1
- Gasolina Adit: 2
- Gasolina Premium: 3
- Gasolina Premium Adit: 4
- Diesel S10 Comum: 5
- Diesel S500 Comum: 6
- Diesel S10 Adit: 7
- Diesel S500 Adit: 8
- Etanol Comum: 9
- Etanol Adit: 10
- GNV: 11

### Como funciona a integração «Apetrus» com o webPosto?

A Apetrus é uma Startup que traz inovações tecnológicas para o mercado de abastecimento de combustível, visando desenvolver soluções que proporcionem maior comodidade, benefícios e impacto social na vida das pessoas. Seus valores fundamentais incluem comodidade, benefícios, impacto social e segurança.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Quais são os pré-requisitos de «Apetrus»?

1- Possuir aplicativo da Apetrus:
- Google Play: https://play.google.com/store/apps/details?id=apetrus.com.br.appcliente&hl=pt_BR
- App Store: https://apps.apple.com/us/app/apetrus/id1475980211
2- Contrato Comercial;

### Como funciona «Integração» em «Apetrus»?

TOKEN: Implementado direto no código, e não possui relação com o posto. Para indicar para a APETRUS qual posto quer realizar alguma ação, seja para pegar informações ou alterá-las, basta enviar o CNPJ na requisição, dessa forma: posto=cnpj.

### Como funciona «Fluxo no PDV» em «Apetrus»?

No momento de finalizar a venda, selecione a opção “Fidelidade”. Em seguida, escolha a opção “Apetrus”, informe o código correspondente e, então, conclua a venda.
ice_video_20240513-155032.mp4

### Como configurar «Apetrus»?

- VISA: 1
- MASTERCARD: 2
- HIPERCARD: 3
- ELO: 4
- MAESTRO: 5
- ALELO: 6
- AMERICANEXPRESS: 7
- DINERSCLUBINTERNATIONAL: 8
- DISCOVER: 9
- JCB: 10
- BANESCARD: 11
- HIPER: 12
- CABAL: 13

### Como funciona a integração «Integração com o Ifood Mercado» com o webPosto?

Atenção! 1- Para utilizar a integração com iFood é necessário entrar em contato com o setor comercial para liberar o contrato do webPosto.
2- Solicitar ao time comercial do webPosto a liberação do aplicativo no portal do Ifood.
Para a integração funcionar, é necessário que o contrato do cliente com o Ifood esteja configurado como MERCADO,e não como RESTAURANTE.

### O que é «Integração com o Ifood Mercado»?

O iFood, referência em delivery na América Latina, investe em tecnologia para conectar consumidores a restaurantes e lojas. Sua integração com o webPosto permite o envio de informações de estoque e a importação de pedidos para o webPostoPDV, facilitando a emissão do cupom fiscal e o registro financeiro da venda.

### Quais são os pré-requisitos de «Integração com o Ifood Mercado»?

A configuração de credenciamento do iFood junto ao webPosto deve seguir a seguinte sequência:

### Como funciona «Liberação do contrato comercial» em «Integração com o Ifood Mercado»?

Solicitar a liberação do Habilitar o contrato comercial no site dos parceiros (entre em contato com o comercial da Quality para isso), após isso irá aparecer a linha do contrato em Integrações.
Obs.: Se o cliente tem mais de 1 loja configurada no Ifood, é necessário que o mesmo informe ao setor comercial o CNPJ da loja e o ID da loja (Item 3 deste manual)

### Como funciona «Autorização do cliente no portal do Ifood Parceiro» em «Integração com o Ifood Mercado»?

1- Entrar no portal do parceiro: https://portal.ifood.com.br/apps 2- Navegar até Aplicativos no menu lateral. 3- Pesquisar pelo aplicativo webPosto-Quality Automação O aplicativo pode aparecer no caminho: 1- Em Meus aplicativos 2- Ou terá que pesquisar pelo aplicativo em Aplicativos disponíveis. 4- Após esse procedimento, é preciso Permitir ou Ativar aplicativo.

### Como funciona «Obter o token para preencher o campo Merchant UUID no webPosto» em «Integração com o Ifood Mercado»?

Obs.: Se o cliente tem mais de 1 loja configurada no Ifood, é necessário que o mesmo informe ao setor comercial o CNPJ da loja e o ID da loja
Para inserir o Merchant UUID em Administração > Integrações > Token Integração > iFood no Retaguarda, siga os passos abaixo:
1. Acesse o Portal do Parceiro iFood.
2. No menu lateral, clique em Minha Loja.
3. Selecione o submenu Loja.
4. Localize o campo ID da Loja e copie o token exibido.
Esse token deve ser colado no campo Merchant UUID dentro do webPosto, confrome o caminho abaixo:
webPosto Retaguarda > Administração > Integrações > Token Integração > Ifood

### Quais são as regras de «Integração com o Ifood Mercado»?

- Contrato e Configurações: O contrato deve estar cadastrado e as credenciais devidamente configuradas.
- Envio do Cardápio: O webPosto realiza o envio completo do cardápio de produtos uma vez por dia, durante a madrugada, para otimizar o uso de recursos e reduzir o impacto no funcionamento do sistema.
- Requisitos dos Produtos:
  - Os produtos devem ter um código EAN válido cadastrado em cadastro/produtos/código de barras.
  - O estoque dos produtos deve ser positivo.
  - Os produtos precisam estar vinculados a um cardápio.
- Atualização de Estoque no iFood: as informações de estoque dos produtos são atualizadas a cada 30 minutos, com a atualização ocorrendo de um produto por vez.
- Imagens dos Produtos: O banco de imagens dos produtos é disponibilizado pelo portal do iFood.
Os cadastros de Cardápio e Categoria compõem a estrutura de integração com o Integração com o Ifood Mercado.
Funcionalidade liberada a partir da versão 24.8 do retaguarda.

### Quais permissões são necessárias para «Integração com o Ifood Mercado»?

Em Administração > Permissão > Permissões marque as opções de Delivery Cardápio e Categoria.

### Como funciona a integração «Liberação do aplicativo webPosto - Somente para o time do webPosto-Comercial» com o webPosto?

Procedimento para o time do webPosto habilitar o processo de integração no Ifood.
Antes de todo o processo o time do comercial webPosto precisa liberar o contrato.
1- Com o ID da Loja do cliente, o time do webPosto precisa solicitar a liberação por parte do cliente, para isso precisa:
Obs.: Se o cliente tem mais de 1 loja configurada no Ifood, é necessário que o mesmo informe ao setor comercial o CNPJ da loja e o ID da loja
1.1- O Time webPosto entrar no Portal do Desenvolvedor: https://merchant-api.ifood.com.br/realms/developer-portal/protocol/openid-connect/auth?client_id=kong-merchant-api&redirect_uri=https%3A%2F%2Fdeveloper.ifood.com.br%2Fpt-BR%2Fauth&state=bc00ed65-a9d0-4166-867f-28624c95bf4b&response_mode=fragment&response_type=code&scope=openid&nonce=2223bcc4-6d76-466b-bad8-66e7206594ed&code_challenge=o3twdQMkLT46yKGbishBy_kJAbFkXT06uhOMfwkMyB4&code_challenge_method=S256
1.2- Navegar em Meus apps > Aplicativos > Clicar no aplicativo webPosto-Quality Automação (Homologado)
1.3- Navegar em Permissões > Pedir autorização, digitar o ID Loja do cliente e clicar em pesquisar: Com isso a loja do cliente aparecerá na consulta abaixo. Basta o time do webPosto clicar em Pedir autorização Após esse processo o Ifood enviará um pedido de autorização no portal do cliente para o aplicativo (webPosto-Quality Automação)

### Como funciona a integração «Super Troco» com o webPosto?

A empresa é focada no auxilio da falta de troco, onde no final da venda é transformado em pontos para concorrer a prêmios.

### O que é «Super Troco»?

O Super Troco é um programa de pontos que ajuda o lojista a minimizar a falta de troco, rentabilizando o seu PDV e agregando valor para o cliente.
O cliente poderá transformar o seu troco em pontos podendo trocar por produtos, serviços, fazer doações, entre outros…, no site Super Troco ou em loja, participando de campanhas promocionais.

### Como funciona «Contrato» em «Super Troco»?

1- Contrato: 99_ Super Troco
2- Criado uma rotina automática para que seja validado se possui contrato Criado e Ativo, assim quando essa rotina rodar será verificado, quais filiais tem o contrato e assim será enviado o cadastro de produto dessa filial.

### Como configurar «Super Troco»?

1 - Super Troco - Operação de Troco:
Indica se deve estar ativo a oferta de Supertroco no modo tradicional (venda).
2- Super Troco - Outras opções de meios de pagamento:
Indica se deve permitir oferta de Supertroco para outros meios de pagamento fora dinheiro.
3- Super Troco- Permitir venda avulsa:
Habilitar ou desabilitar a venda avulsa de Super troco
4- Super Troco - Código PIN do PDV:
Habilitar ou desabilitar o a senha código no PDV
5- Super Troco - Senha:
Habilitar e desabilitar Senha
6- Super Troco- Usuário:
Habilitar ou desabilitar usuário
7- Super Troco - Timeout Gateway:
Indica o tempo de timeout que o sistema deve trabalhar na comunicação com o Supertroco.
8- Super Troco- Habilitar o Super Troco:
Indica se supertroco está habilitado ou não na rede.
9- Super Troco- Aceitar / Rejeitar a oferta no Pinpad:
Aplica-se para terminais que utilizam pinpad e indica se o cliente precisa confirmar (Entra) ou rejeitar (Anula) a oferta do supertroco no pinpad. Se ativado, sistema deve aguardar interação do cliente via pinpad. Lembrando que a opção "Outros" continua com o operador.
No retaguarda e necessário configurar em:
webPosto > Configurações > Transações Financeiras > Troco Digital

### Como funciona a integração «PIX Sicredi» com o webPosto?

O cliente precisa adquirir as seguintes credenciais junto à Sicredi:
Client_ID Client_Secret Certificado digital no formato.pfx

### Como funciona «Envio das Credenciais ao PagPix» em «PIX Sicredi»?

De posse das credenciais, o cliente deve encaminhá-las ao setor comercial do PagPix para realização do cadastro.

### Como funciona «Informação da Chave PIX ao Suporte» em «PIX Sicredi»?

O cliente deve comunicar a chave PIX ao técnico do webPosto (seja da revenda ou do suporte Quality) para que seja configurada nas opções de PDV na retaguarda.
A integração operará de forma semelhante à do PIX da PagPix nos sistemas webPostoPDV e webPostoPay, incluindo o acompanhamento das transações no Fechamento de Caixa e no Movimento de Conta.

### Como funciona a integração «PoshCash» com o webPosto?

Com o app da PoshCash os usuários conseguem acumular e utilizar cashback na rede conveniada.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como configurar «PoshCash»?

Marcar a chave POSHCASH - Ativo como valor = “SIM“.
Entrar em contato com a ATEM - Poshcash para obter as informações das chaves: POSHCASH - Username POSHCASH - Password
Ao copiar e colar o usuário e a senha, verifique se não há um espaço extra no final, pois isso pode causar erro de autenticação no momento da venda.
Necessário atualizar o PDV e o Integra para criação das chaves.

### Como funciona «Produtos» em «PoshCash»?

Como vai funcionar a rotina de produtos: No painel da PoshCash o cliente terá que cadastrar os produtos que tem no webPosto, esse cadastro precisa ter o código Referência do webPosto (Código do produto). Assim a PoshCash conseguirá fazer o De x Para dos produtos.

### Como funciona «Forma de Pagamento» em «PoshCash»?

Será aceito somente uma forma de pagamento no momento da venda;

### Que cuidados devo ter com «PoshCash»?

É necessário informar o CPF no cadastro de funcionário;

### Como funciona a integração «Xodó APP» com o webPosto?

O Xodó APP é um aplicativo de fidelidade de distribuição da empresa Xodó Pagamentos que permite ao cliente descontos nos combustíveis e algumas vantagens para o Posto, no webPosto as vendas realizadas com a integração Xodó APP serão enviadas pelo serviço webPostoXodoAppIntegracao.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração “Xodo-Pagamentos”.

### Como funciona «Instalação do serviço webPostoXodoAppIntegracao» em «Xodó APP»?

Para enviar as vendas realizadas junto a Integração Xodó APP, é necessário instalar um serviço conectado ao banco local do cliente. Coloque o executável webPostoXodoAppIntegracao.exena pasta Servicese crie o atalho conforme a configuração abaixo. Após isso conecte ao banco local, instale o serviço e inicie.

### Como funciona a integração «PontuaX - Siga Multiplicando» com o webPosto?

Atenção! Para utilizar é necessário entrar em contato com o setor comercial da Quality para liberar o contrato de integração.

### Como funciona «Configurando PontuaX no WebPostoPDV» em «PontuaX - Siga Multiplicando»?

Atenção! Para utilizar é necessário entrar em contato com o setor comercial da Quality para liberar o contrato de integração.
Para a utilização do PontuaX no PDV é necessário habilitar as configurações de pagamento referente a essa integração. Basta ir em Cadastro de PDV>Configurações pesquisar PontuaX e habilitar as seguintes chaves:
- [PontuaX - Ativo] - Para ativar o PontuaX no PDV
- [PontuaX - Pontuar Venda] - Para o cliente pontuar nas compras realizadas
- [PontuaX - Resgata Cupom] - Permitir o resgate de cupons promocionais

### Como funciona «Personalize e use o Aplicativo» em «PontuaX - Siga Multiplicando»?

Entre em contato diretamente através do site https://pontuax.com.br/ e personalize, disponibilize na loja e baixe o aplicativo.
Veja alguns exemplos de personalizações:

### Como funciona «Integração webPostoPDV x PontuaX» em «PontuaX - Siga Multiplicando»?

Resgatando produto utilizando o PontuaX
Para resgatar um produto utilizando seus pontos execute a sequência abaixo:
O código gerado será utilizado no PDV ao finalizar a venda
Efetuando uma venda pelo PDV
Ao finalizar uma venda, nas formas de pagamento disponíveis selecione “Fidelidade” CupomPontuaX, e insira o código gerado no aplicativo.
Outra funcionalidade do PontuaX é o acúmulo de pontos, utilizando o CPF no final da venda.

### Como funciona a integração «Value4u» com o webPosto?

Com o app da Value4u os usuários conseguem acumular e utilizar cashback na rede conveniada.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
Se após a configuração nao subir a carga de produtos, fazer uma alteração de preço de produto e aguardar o integra rodar, depois fazer uma nova alteração para o preço atual.

### Como configurar «Value4u»?

[PDV-Value4u Utiliza fidelidade Value4u] [PDV-Value4u Habilitado utilização de CPF] [PDV-Value4u Token] [PDV-Value4u CompanyCode]
Informações fornecidas pela Value4u:
[PDV-Value4u CompanyCode] [PDV-Value4u Token]
Preencha no Retaguarda em Administração > Integrações > Token Integraçãono conjunto Value4u o Token e Company Code.
Preencha as chaves de configuração de cada PDV que irá utilizar a integração.

### Como funciona «Fluxo de CPF» em «Value4u»?

1. Coleta do CPF
  - O cliente deve informar seu CPF ao operador.
  - O operador insere o número no PDV.
2. Consulta ao Cadastro
  - O sistema verifica automaticamente se o CPF está cadastrado no programa de fidelidade.
3. Opções para Clientes Cadastrados
  - Caso o CPF seja encontrado, o PDV exibe as opções:
    - "Ganhar Cashback"
    - "Ganhar Pontos"
4. Fluxo para CPF Não Cadastrado
  - PDV exibe tela de cadastro com campos: • Nome completo • Telefone celular • E-mail (opcional) • Data de nascimento
  - Operador preenche dados com cliente
  - Sistema envia SMS de confirmação para novo cadastro
5. Validação de Segurança
  - Após a seleção, o sistema solicita confirmação via:
    - Código de ativação enviado por SMS para o telefone cadastrado

### Como funciona «Geração do Voucher no App» em «Value4u»?

- O cliente deve gerar o voucher no aplicativo da fidelidade antes de prosseguir com a comprascrcpy_iWu8qUoqKa.mp4

### Como funciona «Opções de Recompensa (Sem Impacto no PDV)» em «Value4u»?

- Ganhar Pontos: Adiciona pontuação à conta do cliente no programa de fidelidade
- Ganhar Cashback: Acumula valor em crédito para resgates futuros
- Ganhar Desconto: Permite selecionar condição de pagamento específica
Observação: Estas opções apenas registram benefícios na fidelidade, sem acionar ações imediatas no PDV
QualityPDV_PAF_QP_NJxM6M30hi.mp4

### Como funciona «Aplicação de Desconto via Voucher» em «Value4u»?

- Quando o cliente opta por "Ganhar Desconto" e informa o voucher no PDV:
  - O sistema automaticamente bloqueia todas as opções de pagamento
  - Mantém disponível apenas a condição de pagamento selecionada no app

### Como funciona «Resgate de Pontos e Uso de Cashback» em «Value4u»?

- Para produtos elegíveis:
  - O PDV aplica automaticamente o desconto correspondente

### Que cuidados devo ter com «Value4u»?

- O voucher deve ser gerado previamente no aplicativo
- Resgates de cashback/pontos requerem elegibilidade do produto

### Como funciona a integração «ClubGas (Envio de Informações)» com o webPosto?

Esta página tem como objetivo orientar sobre as configurações necessárias para o envio de informações de vendas com desconto ao programa ClubGas.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Qual é o passo a passo de «ClubGas (Envio de Informações)»?

Após o setor comercial fazer a liberação, em Administração > Filial > Integraçãono Retaguarda a linha da integração ClubGas irá aparecer, após isso, clique em Incluir, depois em Copiar e após salvar.

### Como funciona «Vincular a chave de Integração no Portal da ClubGas» em «ClubGas (Envio de Informações)»?

O cliente deverá colar a chave copiada no webPosto Retaguarda no Portal da ClubGas ou entrar em contanto da ClubGas informando a chave.

### Como funciona «Inserir ClubGas nas Descrições» em «ClubGas (Envio de Informações)»?

Cliente - Se desejar enviar as vendas de um cliente pela Integração ClubGas em seu Cadastro, na Descrição, deverá conter o termo ClubGas, conforme a imagem abaixo:

### Como funciona «Tabela de Preço» em «ClubGas (Envio de Informações)»?

Se desejar enviar as vendas da Integração ClubGas que utilizaram uma Tabela de Preço, na Descrição do seu Cadastro, deverá conter o termo ClubGas, conforme a imagem abaixo:

### Como funciona «Cartão de Preço» em «ClubGas (Envio de Informações)»?

Se desejar enviar as vendas pela Integração ClubGas que utilizaram Cartão de Preço, na Descrição do seu Cadastro, deverá conter o termo ClubGas, conforme a imagem abaixo:

### Como funciona «Cadastro de Bicos» em «ClubGas (Envio de Informações)»?

É necessário preencher o campo de Produto - Fiscal no cadastro de Bicos.

### Como funciona a integração «ClubGas com webPostoPDV Fidelidade» com o webPosto?

Esta página visa orientar sobre a configuração e o funcionamento do programa de fidelidade ClubGas.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
Contrato: ClubGas
Atualizar o PDV, PAY e Serviços para a última versao!

### Como funciona «Vincular URLs e usuário e senha em Integrações» em «ClubGas com webPostoPDV Fidelidade»?

Em Administração > Integrações, acesse a aba de Fidelidades Integrações, e clique em “+“ para adicionar a linha com as URLS da fidelidade ClubGas.
Em Fidelidade seleciona a opção “CLUBGAS“, abaixo temos a lista das URLS, basta copiar e incluir nos campos.
URL Voucher
https://clubgas-api.azurewebsites.net/api/v1/IntegracaoSysPosto/validar-abastecimento
URL Finalizar Venda
https://clubgas-api.azurewebsites.net/api/v1/IntegracaoSysPosto/confirme-abastecimento
URL Cancelamento
https://clubgas-api.azurewebsites.net/api/v1/IntegracaoSysPosto/validar-abastecimento
URL Gerar token
https://clubgas-api.azurewebsites.net/api/v1/Usuario/login
Obtenha o usuário e senha com a ClubGas e preencha nos campos.

### Como funciona «Funcionamento no webPostoPDV» em «ClubGas com webPostoPDV Fidelidade»?

No momento da finalização da venda no PDV, o cliente deverá informar o código do voucher na opção “Fidelidade” para registrar o desconto correspondente no abastecimento. Em seguida, deverá selecionar a forma de pagamento para quitar o valor restante após a aplicação do desconto.

### Como funciona a integração «Integração com o Ze Delivery» com o webPosto?

Atenção! 1- Para utilizar a integração com o Zé Delivery é necessário entrar em contato com o setor comercial da webPosto para liberar o contrato ( Contrato: 119 - Zé Delivery).
2- Atualizar o webPostoPDV para a versão 25.06 ou acima.
3- Subir a versão do Retaguarda para a versão 25.06 por causa da configuração do Merchant ID em Administração\Integrações\Token Integração

### O que é «Integração com o Ze Delivery»?

O Zé Delivery é um aplicativo desenvolvido pela AmBev, uma empresa brasileira de bebidas. O serviço foi lançado em 2016 e permite que os usuários façam entregas de bebidas diretamente na porta de casa através do aplicativo ou do site. O aplicativo seleciona a loja disponível mais próxima da localização do usuário para realizar a entrega

### Como funciona «Liberação do contrato comercial» em «Integração com o Ze Delivery»?

Solicitar a liberação do contrato junto ao comercial da webPosto, após isso irá aparecer a linha do contrato em Integrações.

### Como funciona «Obter o Id do cliente no portal do Zé Delivery para preencher o campo Merchant ID no webPosto» em «Integração com o Ze Delivery»?

Para pegar o id do cliente, basta acessar o portal do Ze Delivery, ao lado esquerdo selecionar a opção “MINHA CONTA”, em Informações da Conta \ Informações Gerais, logo abaixo do CNPJ mostrará o ID, esse ID deve ser copiado e colado no campo Merchant ID dentro do webPosto, conforme os caminhos abaixo:
No portal do Ze Delivery
No webPosto:
webPosto Retaguarda > Administração > Integrações > Token Integração - Zé Delivery.

### Como funciona «Habilitar o app webPosto no portal do Ze Delivery» em «Integração com o Ze Delivery»?

Para habilitar o app webPosto, basta acessar o portal do Ze Delivery, ao lado esquerdo selecionar a opção “MINHA CONTA”, em Integrações, logo abaixo mostrará o app webPosto, basta habilitar.

### Quais são as regras de «Integração com o Ze Delivery»?

Chave de configuração do PDV
Para habilitar o Menu de Delivery é necessário marcar a chave “DELIVERY - Ativar Menu de Pedidos“ como SIM.

### Como funciona «Para utilizar a integração do produto, o usuário precisa» em «Integração com o Ze Delivery»?

Colocar o código referencia do webPosto no cadastro dos produtos da plataforma do Zé Delivery:
webPosto:
Disponibilidade do Produto na tela do Zé Delivery.

### Como funciona «Fluxo no webPostoPDV e Portal Zé Delivery» em «Integração com o Ze Delivery»?

- Todo o procedimento deve ser feito no portal do Ze Delivery, Aceitar, Cancelar, Rejeitar.
- A confirmação do pedido do Zé delivery será pela própria tela do Seu Zé, quando o mesmo for aceito, irá aparecer na coluna de Em produção do PDV.
- Concluir Pedido: Ao clicar no botão de concluir, será impresso um cupom fiscal da venda.
- Cancelar pedido: Cancela o pedido apenas no PDV (O cancelamento do pedido deverá ser feito no portal do Seu Zé).
- Coluna de Concluído: Quando o motoboy concluir o Pedido.
chrome_xIjVCsYgl7.mp4

### Como funciona o WP ID?

O wP ID é uma tecnologia que reconhece automaticamente a placa do veículo, faz uma consulta na tabela FIPE e ajuda a reduzir o erro de abastecimento com produto errado no veículo.
Observação:
- Requer liberação de contrato! Se o chamado pego for para fazer uma nova integração, acionar o André Oliveira.
- São usadas câmeras específicas para a integração

### Como funciona «Lista de câmeras homologadas» em «Como funciona o WP ID»?

- Intelbras: VIP 5460 LPR IA
- Intelbras: VIP 7250 LPR IA FT G2
- Alphadig: PCAM4220PN
- Dahua Technology: ITC413-PW4D-IZ1

### Como funciona «Fluxo» em «Como funciona o WP ID»?

1 - Quando o automóvel para em frente a bomba, a câmera envia essa placa para o servidor webPosto;
2 - No momento em que o frentista tira o bico da bomba, o webPosto consulta a placa do automóvel na tabela FIPE , a fipe nos retorna o produto do veículo, nesse momento o webPosto valida o produto na bomba de combustível, liberando apenas o bico correspondente.
Para chegar nessa tela mostrada no Print acima, basta no PDV, clicar nas 3 linhas inferiores do lado direito, depois clica no botao Consultas e depois no botão Leitura Placa.
Caso a camera envie uma placa errada e no momento do abastecimento travar o bico, basta seguir o procedimento acima, quando abrir a tela das placas, basta selecionar a placa e depois clicar no botao Limpar Leitura.
Além disso, é possível instalar painéis digitais, TVs ou um tablet ao lado das bombas. Esses dispositivos mostram ao motorista informações importantes, como uma mensagem de boas-vindas, os detalhes do abastecimento em tempo real, a placa do veículo e uma notificação quando o processo é concluído.
Observação:
- Atualmente temos cerca de 24 postos integrados ao wP ID. Todas as integrações foram realizadas, testadas e validadas por mim ( André Oliveira) e por responsáveis de cada revenda que tiveram instalações em seus clientes.
- Pode acontecer do serviço webPostoCameraIntegracao parar, quando isso ocorrer, o sistema deixa de ler a placa do veículo e, consequentemente, deixa de validar o produto correto para abastecimento.
- Em alguns casos, o serviço webPostoCameraIntegracao aparenta estar em execução, porém o Windows deixa de gerenciá-lo corretamente. Nessa situação, basta finalizar o processo e reiniciar o serviço para normalizar o funcionamento.
- Leitura incorreta da placa: pode ocorrer da câmera enviar uma placa errada para o webPosto. Esse cenário deve ser analisado caso a caso, verificando registros de erro e possíveis causas, como:

### Como funciona a integração «Integração RTI Gotas» com o webPosto?

Verifique com o setor comercial a liberação do contrato.
A integração RTI Gotas permite gerar cupons de liberação de equipamentos (ex.: calibragem, troca de óleo, banho) diretamente no resgate de brindes do PDV.

### Como funciona «Verificar a Integração» em «Integração RTI Gotas»?

Administração > Integrações
Validar a integração: API - Integração - RTI Gotas

### Como funciona «Cadastrar o Token da Filial» em «Integração RTI Gotas»?

Administração > Integrações > Token Integrações > Gotas Control (RTI)
Campo Token: cole a chave fornecida pelo Gotas
Salve e execute o Integra para refletir no PDV

### Como funciona «Cadastrar o Código Externo do Brinde» em «Integração RTI Gotas»?

Cadastros > Premiação > Brindes
Incluir/Editar o brinde
Preencher Código Externo com o id_brinde do Gotas

### Como funciona «Uso no PDV (Resgate com Integração)» em «Integração RTI Gotas»?

1. No PDV, identifique o cliente (Menu > Venda > Identificar Cliente ou F12)
2. Clique no ícone de troféu para abrir os brindes
3. Selecione um brinde com Código Externo informado e integração habilitada
4. Confirme os dados e avance para gerar o cupom automaticamente.
5. Aguarde a confirmação em tela: se aprovado, o cupom será impresso no comprovante; se houver falha, será exibida uma mensagem orientando o próximo passo.

### Como funciona «Impressão e Mensagens» em «Integração RTI Gotas»?

- Quando aprovado: o comprovante traz o cupom de liberação e uma mensagem de sucesso.
- Quando não aprovado: não imprime comprovante nem desconta pontos; a tela informa o motivo.
- Brinde sem integração Gotas: o layout permanece inalterado (sem seção de cupom).

### Como funciona «Boas Práticas» em «Integração RTI Gotas»?

- Confirme que o Contrato RTI Gotas está habilitado e vinculado a um usuário do PDV
- Garanta que o Token está atualizado na filial correta e que o Integra foi executado
- Verifique se o Código Externo do brinde corresponde exatamente ao id_brinde do Gotas

### Como funciona a integração «Hubii» com o webPosto?

Este manual tem como objetivo orientar sobre os pré-requisitos, configurações necessárias no webPosto (Retaguarda) e a operação no webPostoPDV para a utilização da integração com a plataforma Hubii.
https://hub.homolog.hubii.co/entrar

### O que é a Hubii?

A Hubii atua como uma integradora operacional que unifica os pedidos recebidos através de aplicações e plataformas parceiras numa única interface.
Requisitos técnicos sobre versão para funcionamento: webPostoPDV: 26.06.5.7 ou superior Retaguarda: 26.6.1.58 ou superior
Abertura de chamado obrigatória junto à Hubii Antes de iniciar as configurações no webPosto PDV, é necessário que o estabelecimento abra um chamado diretamente com o suporte da Hubii solicitando:
- Ativação da integração com o webPosto.
- Desativação da emissão de Nota Fiscal pela Hubii.

### Como configurar «Hubii»?

É necessária a liberação do contrato pelo setor Comercial.
Após a liberação do contrato, o processo de integração é realizado por meio do código UUID (ID do Hub). Esse código está localizado no portal externo em: Configurações > ID do Hub > Copiar.
Após copiar o código ID, insira-o no campo UUID, localizado no Retaguarda em: Administração > Integrações > Token Integração > Hubii.

### Como funciona «Cadastro de Administradora (Hubii)» em «Hubii»?

Localização: Retaguarda > Cadastros > Administradoras > Cadastro > Dados
Para identificação correta das transações via Hubii é necessário configurar em Administradora PDV Móvel a seguinte nomenclatura:
HUBII

### Como configurar «Hubii» (Configuração de PDV (Hubii))?

Localização: Retaguarda > Cadastros > PDV > Cadastro > Configuração
É necessário habilitar a chave "DELIVERY - Ativar Menu de Pedidos" para "SIM".

### Como funciona «Fluxo de aceite de pedidos no painel (Hubii)» em «Hubii»?

Atenção: Os pedidos originados em plataformas parceiras não caem automaticamente para faturamento no PDV. É obrigatório realizar previamente o aceite do pedido dentro do portal da Hubii.
1 - Identificação de Novos Pedidos.
- A coluna lateral direita "Aguardando Resposta" permanece fixa na tela, independentemente do menu acessado no portal da Hubii (Dashboard, Pedidos, Produtos, etc.);
- Assim que um novo pedido for gerado em plataformas parceiras, ele será exibido nessa barra lateral acompanhado do tempo limite de atendimento (SLA / Coleta);
- Clique sobre o card do pedido para abrir a visualização detalhada de produtos, valores e dados da entrega.
2 - Aceite e Confirmação do Pedido.
- Na tela de detalhes do pedido, confira a lista de produtos e quantidades;
- Na barra inferior de ação, clique no botão verde Aceitar;
- Na janela de confirmação que será exibida ("Aceitar Pedido?"), selecione Aceitar pedido;
Importante: Após a confirmação do aceite no portal da Hubii, o pedido é integrado em tempo real e fica disponível para atendimento e faturamento no menu de Delivery do webPostoPDV.

### Como funciona a integração «Sem Liberação (Contrato)» com o webPosto?

- webPostoPDV Fidelidade
- Conecta
- Epay
- Petrobras (Vibra)
- Cofres
- Ticketlog
- Ame Digital
- Troca de arquivos com o Lubrax + System (Inforlub) e CheckApp
- Integração com Duchas
- Shell (Raízen)
- Integração com o Baratão Combustíveis
- Sem Parar
- CRM ROCK com webPostoPDV Fidelidade
- SouTag
- Trocopay (Rodobank)

### Como funciona a integração «webPostoPDV Fidelidade» com o webPosto?

A integração webPostoPDV Fidelidade tem o objetivo de integrar com uma fidelidade de uma forma genérica. Ou seja sem a necessidade de desenvolvimento por parte do time webPosto.
Sendo assim a fidelidade que tem o interesse de integrar com webPostoPDV, basta desenvolver a sua rotina de fidelidade para as APIs do PDV, sem a necessidade de uma liberação de contrato comercial.
Atualmente essa rotina só funciona no webPostoPDV e webPostoPay.
Fidelidades já integradas:
- Fidelizec
- Clubgas
- VantagensGulf
- Clube_Fidelidade_CRM
- CLUBE_CERTO
- CLUBE_TRAPEZIO
- SwitchPass
- PMDF
- RETORNA_MAIS
- LEVA+
- Orbitech
Vídeo do fluxo de funcionamento no webPostoPDV:
Integração Fidelidade API Generica - ALTERAÇÃO.mp4

### Como configurar «webPostoPDV Fidelidade»?

- Para configurar no webPosto:
A configuração é feita no webPosto Retaguarda, em Administração > Integrações > Integração Fidelidade:
Precisa preencher os campos:
Fidelidade: Nome da fidelidade que deseja integrar com webPostoPDV. Esse nome tem que ser informado ao time de Produtos webPosto para que seja feito o cadastro do mesmo.(Esse nome não pode ser alterado posteriormente)
URL Voucher: Essa url seve para que o webPostoPDV possa enviar o voucher digitado pelo operador do PDV para a fidelidade, nesse endpoint será enviado voucher e dados da venda. (O voucher é informado pelo cliente final ao operador do caixa)
URL Finalizar Venda: Essa url tem a finalidade de enviar a venda completa, assim que o operador do caixa finaliza a venda, o webPostoPDV envia a venda (Cliente, Produtos, Formas de pagamento) para a fidelidade.
URL Cancelamento: Essa url tem a finalidade de enviar o cancelamento da venda para a fidelidade. Ou seja após a emissão do cupom fiscal, se o operador de caixa efetuar o cancelamento da venda, o webPostoPDV dispara esse cancelamento para a fidelidade.
URL Gerar Token: Essa url tem a finalidade de fazer a autenticação da integração entre os dois sistemas (webPostoPDV x Fidelidade). Com essa url o webPostoPDV envia (usuário, senha, codigoEmpresa) para a fidelidade, e assim retorna para o webPosto um Token para ser utilizado nas rotinas acima.
Usuário: para fazer autenticação da integração.(Fornecido pela fidelidade)
Senha: para fazer autenticação da integração.(Fornecido pela fidelidade)
Token Fixo: Essa opção tem a finalidade de utilizar somente um token fixo, em todas as requisições de (URL Voucher, URL Finalizar Venda, URL Cancelamento). Sem a necessidade de usuário e senha e a fidelidade gerar um bearer token.
Quem utilizar a opção de URL Gerar Token não pode utilizar a opção de Token Fixo.

### Como funciona «Fluxo 1 – Credenciais para integração» em «webPostoPDV Fidelidade»?

1- Configuração necessária no webPosto:
A configuração das URLs, devem ser feitas no webPosto Retaguarda (Administração > Integrações > Integração Fidelidade). Assim será criado automaticamente uma linha nessa tela abaixo para configurar as URLs.
Essas URLs tem que ser criadas pelo parceiro de integração.
2- Utilizando (URL Gerar Token, usuário, senha):
Para todas as requisições, o webPosto necessitará de um bearer token gerado pela api da fidelidade fazendo um POST, onde o webPostoPDV irá enviar os seguintes dados no body:
Como ficará a configuração no webPosto Retaguarda:
Esse procedimento serve para que a fidelidade devolva um bearer token.
- usuario: Usuário informado pela software de fidelidade para poder realizar a geração do ticket.
- senha: Senha informada pela software de fidelidade para poder realizar a geração do ticket.
- codigoEmpresa: Código CNPJ enviado com máscara Ex.: 10.825.333/0002-91
Obs.: O token tem que ser retornado no Header do endpoint. Exemplo:
{ "bearerToken":"8c7d1218171a59d187ed04caab560d5d8bfe7f1241184e2264462932a77f90d7dfa981e485d24b51b7339859262562d2be82c9099828d913ae1e59b6c6" }
3- Utilizando Token fixo:
Para a fidelidade que for utilizar o Token fixo, não pode utilizar (URL Gerar Token, Usuário, Senha) - Item 2.
O Token precisa ser gerado pela fidelidade que irá fazer a integração, com esse token o webPostoPDV irá utilizar em todas as requisições das chamadas (URL Voucher, URL Finalizar Venda, URL Cancelamento). Assim o token só precisa ser gerado uma única vez e configurado.
Como ficará a configuração no webPosto Retaguarda:

### Como funciona «Fluxo 2 – webPostoPDV envia código do voucher e dados da venda» em «webPostoPDV Fidelidade»?

1- O usuário inicia a venda dos produtos no webpostoPDV.
2- Quando o usuário avança para a tela de formas de pagamento, ele tem a opção de acionar a integração com a fidelidade. Nesse momento inicializa o processo de validar o voucher do Aplicativo da fidelidade, assim será enviado o pacote com os seguintes dados da venda:
- codigoEmpresa: Código CNPJ enviado com máscara Ex.:10.353.336/0001-91
- codigoVoucher: Código do Voucher exibido no aplicativo do cliente
- horaVenda: Hora que é realizada a venda Ex.: 14:13:50
- dataVenda: Data fiscal que a venda é realizada 08/12/2023
- codigoVenda: Código único da Venda.
- produtos: Array de produtos que são contidos na venda
- prazos: Array com os prazos informado pelo consumidor.(Configuração no webPosto)
Detalhamento array de Produtos:
- codigoColaborador: Código do funcionário que realizou a venda do item
- nomeColaborador: Nome do funcionário que realizou a venda do item
- codigoProduto: Código do Produto
- nomeProduto: Nome do produto
- valorVenda: Valor total do produto
- quantidade: Quantidade vendida
- valorUnitario: Valor unitário do Produto
- codigoSequencia: Código de sequência do item usado no webPosto para identificar o produto.
Detalhamento array de Prazos:
- descricaoFormaPagamento: String com o nome da forma de pagamento(dinheiro, cartão, transferencia)
- tipoPagamento: Código do tipo de pagamento.
- idFormaPagamentoAC: ID da forma de pagamento mesmo do campo tipoPagamento
- valorPagamento: Valor da forma de pagamento informado no PDV.
- idTransacao: ID de transação da forma de pagamento. Será enviado vazio.
Campos tipoPagamento e idFormaPagamentoAC: 1 - Dinheiro 2 - Cartão Crédito 3 - Cartão Débito 4 - Vale/Cartão frota (Cartão/TEF) 5 - Carteira Digital 6 - Cheque a Vista 7 - Cheque a Prazo 8 - Notas (Promissória acordo entre posto/consumidor) 9 - Carta Frete 10 - Vale Financeiro 11- Transferência bancaria
3- Enviando as formas de pagamento que o consumidor final vai utilizar na venda:

### Como funciona «Fluxo 3 – webPostoPDV recepciona o retorno do Fluxo 2» em «webPostoPDV Fidelidade»?

1- Após o webPostoPDV enviar o Fluxo 2 para a Fidelidade, a mesma terá que retornar o JSON abaixo:
- idTransacao: código único da transação que será armazenado para o webPosto realizar o cancelamento ou finalização da venda.
- tipoCodigo: D = Desconto na venda, R = Resgate de CashBack, P = Pontuação
- valorCashBack: Caso tipoCodigo seja igual a R deverá ser preenchido esse campo
- valorPorUnidadeDesconto: Caso o tipo de voucher seja D deverá ser preenchido este campo.
- mensagemErro: Apenas deverá ser informado caso ocorra um erro na transação.
- tipoPagamento: Esse campo aceita as formas de pagamento para aplicar desconto.
- produtos: Json Array de Produtos que será explicado no próximo tópico.
2- Retorno do campo tipoCodigo:
2.1- O que pode ser retornado no campo tipoCodigo. (D, R ou P) onde:
D = irá fazer com que o sistema de fidelidade gere um desconto para o cliente, que poderá ser no valor do item ou no Valor unitário do produto diretamente.
R = irá fazer com que seja gerado um cashback para o cliente no sistema.
P = irá informar a software fidelidade que houve um acúmulo para o cliente.
2.2- Quando é retornado para o PDV o tipoCodigo = D:
valorPorUnidadeDesconto = Caso seja enviado esse campo com valor, o webpostoPDV irá aplicar o desconto nos itens.
Caso contrario não seja enviado, o webPostoPDV irá verificar o campo valorUnitario(No array de retorno dos produtos) se esta diferente do que foi enviado no item 1.
3- Json Array de Pagamentos no retorno.
"tipoPagamento": [ 1, 3, 11 ]
Códigos aceitos:
0 - Todos (Primeiro campo se passado iremos utilizar para permitir todas as formas de pagamento) 1 - Dinheiro 2 - Crédito (Cartão/TEF) 3 - Débito (Cartão/TEF) 4 - Vale (Voucher de cartão) (Cartão/TEF) 5 - Carteira Digital 6 - Cheque a Prazo 7 - Cheque a Vista 8 - Notas (Promissória acordo entre posto/cliente) 9 - Carta Frete 10 - Vale Financeiro 11 - Transferência Bancária (PIX Manual/QRCode, PIX CARTÃO/TEF)

### Como funciona «Fluxo 4 – webPostoPDV envia a venda completa para a fidelidade» em «webPostoPDV Fidelidade»?

1- Após a finalização da venda no PDV, o sistema irá enviar uma confirmação da transação para a fidelidade com os seguintes dados.
- codigoEmpresa: Código CNPJ enviado com máscara Ex.:10.353.336/0001-91
- codigoVenda: Código único da Venda.
- idTransacao: Código único de transação retornado pela Software de fidelidade informado no tópico anterior.
- produtos: Json Array de Produtos.
- pagamentos: Json Array de Pagamentos.
Json Array de Produtos:
- codigoColaborador: Código do funcionário que realizou a venda do item
- nomeColaborador: Nome do funcionário que realizou a venda do item
- codigoProduto: Código do Produto
- nomeProduto: Nome do produto
- valorVenda: Valor total do produto
- quantidade: Quantidade vendida
- valorUnitario: Valor unitário do Produto
- codigoSequencia: Código de sequência do item usado pelo webPosto para identificar o produto.
Json Array de Formas de Pagamento:
- descricaoFormaPagamento: Descrição da forma de pagamento cadastrada no webPosto
- tipoPagamento: Código da forma de pagamento
- valorPagamento: Valor de pagamento do prazo
- idTransacao: Código único de transação retornado pelo Software de fidelidade informado no tópico anterior. Apenas será preenchido para cashback.
- idFormaPagamentoAC: ID da forma de pagamento do webPosto
Exemplo do envio de venda completo:
curl --location 'https://api.testes.com/api/integration/webhooks/web_postos/venda' \ --header 'Content-Type: application/json' \ --header 'Authorization: Bearer 8c7d1218171a59d187ed04caab560d5d8bfe7f1241184e2264462932a77f90d7dfa981e485d24b51b733985975d9e3870e4289a4fda65c10e8c4a1a2b487825f569d0580508daa044fdc2cbf7832318cd33515262562d' \ --data '{ "codigoEmpresa": "49.651.146/0001-96", "codigoVoucher": "D1", "horaVenda": "2026-03-17T08:27:13", "dataVenda": "27/01/2026", "codigoVenda": "32746", "valorTotal": 99.9, "descontoTotal": 0, "produtos": [{ "codigoSequencia": 1, "codigoColaborador": 11, "nomeColaborador": "SUPORTE", "identificadorProduto": "000015", "codigoProduto": "00015", "descontoVenda": 0, "valorVenda": 99.9, "quantidade": 10, "valorUnitario": 9.99, "nomeProduto": "GOMA DE MASCAR TRIDENT 14S INTENSE " }], "prazos": [{ "descricaoFormaPagamento": "transferencia", "tipoPagamento": 11, "idFormaPagamentoAC": 11, "valorPagamento": 99.9, "idTransacao": "" }] }

### Como funciona «Fluxo 5 – webPostoPDV envia o cancelamento da venda» em «webPostoPDV Fidelidade»?

1- Se houver cancelamento de venda no webPostoPDV, o sistema irá enviar o pacote:
- codigoEmpresa: Código CNPJ enviado com máscara Ex.:10.825.333/0002-91
- codigoVenda: Código único da Venda.
- idTransacao: Código único de transação retornado pela Software de fidelidade informado no tópico anterior.
Após o cancelamento da venda, a fidelidade deverá retornar o pacote com os seguintes dados.
- codigoEmpresa: Código CNPJ enviado com máscara Ex.: 10.825.333/0002-91
- codigoVenda: Código único da Venda.
- idTransacao: Código único de transação retornado pela Software de fidelidade informado no tópico anterior.
- Exemplo do endpoint VENDA/ENVIAR:
Esse endpoint tem a função de enviar os dados da venda para o parceiro, fazendo um POST.
- Exemplo do endpoint VENDA/VALIDAR:
Esse endpoint tem a função de validar o voucher digitado pelo frentista na hora da venda. Assim fazendo POST para o parceiro.
No JSON enviamos o campo codigoVoucher, esse campo enviamos como uma string, assim fica disponível utilizar no voucher os dados (Número do voucher gerado no aplicativo do parceiro, CPF do consumidor, CNPJ, ou qualquer outro tipo de identificação de voucher).
Obs.: A fidelidade só pode mudar o status do voucher para “utilizado” após o envio do pós-venda ou envio completo da venda.
- Exemplo do endpoint VENDA/CANCELAR:
Esse endpoint tem a função de enviar o cancelamento de uma venda para o parceiro, assim quando o frentista efetuar o cancelamento da venda que foi enviado no endpoint ENVIAR, essa venda será enviada nesse endpoint CANCELAR.
Sendo os 3 campos da imagem obrigatórios.
Projeto em Kotlin(IntelliJ Idea), com dados mocados:
Para utilizar esse projeto basta abrir na IDE IntelliJ com JDK 21 ou superior. Depois executar o projeto na IDE e deixar rodando.
No webPosto Retaguarda precisa configurar as URLs de exemplo:
http://localhost:8080/voucher
http://localhost:8080/venda

### Como funciona a integração «Conecta» com o webPosto?

- Aceite (Conecta)
- Configurações (Conecta)
- Vínculo de Produtos (Conecta)
- Km de Vantagens (Conecta)
- Abastece Aí Digitado (Conecta)
- Abastece Aí QrCode (Conecta)
- Pró-Frotas (Conecta)
- Clube Vip (Conecta)
- Jet Oil (Conecta)
- Oferta é Sua (Conecta)
- Resumo de Conferência (Conecta)
- Conciliação KMV Abastece Aí (Conecta)
- Relatórios (Conecta)

### Como funciona a integração «Aceite (Conecta)» com o webPosto?

Para habilitar as funcionalidades o cliente deverá realizar o aceite ao Conecta. Login para parceiros
Atenção! A integração não é realizada de forma automática, precisa ser solicitada para a Quality via suporte.

### Como funciona a integração «Configurações (Conecta)» com o webPosto?

O primeiro passo é habilitar o botão que abrirá a tela de Vínculos de Produtos em Administração > Integrações,marcando a caixa "Habilitado" na respectiva aba.

### Que cuidados devo ter com «Configurações (Conecta)»?

Será permitida a venda de produtos locais distribuídos da seguinte forma:
a. 20 produtos locais para a loja; b. 30 produtos locais para a padaria. (Somente lojas com padaria); c. 1.000 produtos locais para a pista; As franquias de lubrificação (Jet Oil e Jet Oil Motos) não utilizarão produtos locais.

### Como funciona «Cadastro de PDV» em «Configurações (Conecta)»?

Dentro do Cadastro de PDV deverá ser selecionado qual Componente este PDV pertence, inclusive para os PDV do tipo Mobile (Pay).
- Área de Abastecimento (Pista)
- AM/PM (Conveniência/Loja)
- Jet Oil (Troca de Óleo)

### Que cuidados devo ter com «Configurações (Conecta)» (Atenção as regras descritas no Cadastro de PDV)?

a. A AM/PM vender todos os produtos: loja, de pista e de lubrificação. b. A pista poderá vender tanto produtos de pista quanto de lubrificação. c. O Jet Oil só poderá vender produtos de Jet Oil. d. Qualquer outro caso que não reflita as permissões acima não será autorizado pelo sistema.

### Como funciona a integração «Vínculo de Produtos (Conecta)» com o webPosto?

Após habilitado, é necessário vincular os produtos na tela abaixo, em Configurações. Em "Filtro" digite uma palavra-chave para auxiliar na busca.
Para realizar o vínculo, abra a tela e selecione o produto desejado à direita conforme abaixo, e selecione qual é o produto cadastrado no webPosto, poderá ser utilizado a opção de Somente Vinculados/Sugeridos quando estiver fazendo o vínculo pela primeira vez, ao marcar e consultar, o sistema irá destacar na cor laranja os produtos sugeridos, aí basta salvar e o sistema irá fazer o vínculo destes produtos sugeridos.

### Como funciona «Vínculo de Produtos Kits» em «Vínculo de Produtos (Conecta)»?

Em Cadastro de Produto, realizar o cadastro do Kit, necessário especificar Tipo Kit.
Na aba Preços, informar o Preço de Venda do kit.
Em Insumos, inserir os produtos que serão inclusos no Kit. Em Produto, selecionar o produto especifico do Kit.
Ao selecionar um Insumo Variável, ele será especificado no momento da venda.
Para vincular ao código, basta acessar a aba conforme a imagem abaixo e selecionar o que deseja vincular ao Kit.

### Como funciona «Vínculo de Produtos Livres» em «Vínculo de Produtos (Conecta)»?

Mesmo que o produto esteja dentro da quantidade de produtos locais que podem ser vendidos, é necessário vincular os Produtos Livres, pesquise em "Filtro" por "LIVRE" e faça o vínculo em algum produto livre de acordo com a categoria. Abaixo temos o exemplo de vínculo de PRODUTO PISTA LIVRE.
O vínculo poderá ser feito na tela de Configuraçõesou por dentro do cadastro de Produto.

### Como funciona «Cadastrar pela base» em «Vínculo de Produtos (Conecta)»?

Caso não tenha um produto na base do webPosto, selecione conforme abaixo, e na tela de pesquisa dos produtos clique em Cadastrar.
Preencha todas as informações necessárias para o produto e depois em Salvar.
Na tela de Cadastro de Produtos também é possível verificar quais produtos já estão vinculados pela caixa Marcada ou Desmarcada conforme abaixo:
No Relatório de Vendas por Período é possível acompanhar o percentual de produtos vinculados ou não, de acordo com as vendas do período selecionado.

### Como funciona a integração «Km de Vantagens (Conecta)» com o webPosto?

Verificar a adesão ao Conecta e o vínculo de produtos em Aceite (Conecta)

### Como funciona «Primeiros passos» em «Km de Vantagens (Conecta)»?

Com todas as Configurações feitas no Retaguarda, em toda a venda aparecerá antes da tela de Pagamento se deseja inserir o CPF do Cliente para acumular Quilômetros no programa Km de Vantagens. O fluxo será:
Informar o CPF do cliente> Selecionar a Forma de Pagamento >Comunicar com o Km de Vantagens

### Quais são os benefícios de «Km de Vantagens (Conecta)»?

Caso o CPF seja inválido aparecerá o aviso abaixo:
Se o CPF pertencer a um funcionário aparecerá o aviso abaixo:
Se o CPF for Inválido de um Funcionário o aviso abaixo aparecerá:

### Como funciona «Bloqueios ao Adicionar Produtos a venda» em «Km de Vantagens (Conecta)»?

Ao adicionar Produto a Venda [F11], caso o produto não esteja vinculado o aviso abaixo irá aparecer:
Caso o Produto não obedeça a uma das regras do Componente PDV, descrito acima neste manual, como o exemplo abaixo (Tentativa de vender Produto AM/PM na Pista) o sistema irá avisar conforme abaixo:

### Quais são os benefícios de «Km de Vantagens (Conecta)» (Km de Vantagens no webPostoPay)?

Para habilitar o Km de Vantagens no webPostoPay, basta marcar a chave [PAY - Permite informar CPF para pontuar no Km Vantagens ao final da venda] = SIM.
O Km de Vantagens só acumula pontos em vendas que não sejam pelo Abastece Aí digitado ou QrCode
Feito isso, a funcionalidade estará habilitada no WebPostoPay, para inserir o CPF do cliente e acumular os pontos conforme abaixo:

### Como funciona a integração «Abastece Aí Digitado (Conecta)» com o webPosto?

Verificar a adesão ao Conecta e o vínculo de produtos em Aceite (Conecta) e Vínculo de Produtos (Conecta)

### Como configurar «Abastece Aí Digitado (Conecta)»?

É necessário criar uma Administradora do tipo Carteira Digital com a descrição ABASTECE AI com a flag [Administradora PDV Movel] marcada e configurada como ABASTECE_AI.
Cadastro de PDVDentro do Cadastro de PDV deverá ser selecionado qual Componente este PDV pertence, inclusive para os PDV do tipo Mobile (Pay). Verifique se não há bloqueios de forma e tipo de pagamento nas chaves destacadas abaixo.
Para restringir a chave PDV-Formas Tipo Pagamento Permitidos(em branco Permite Todas), a nomenclatura utilizada no campo de Valor: “ QRCODE “.
Verifique também a chave configuração {Permite lançamento automático em dinheiro AbasteceAí} para quando há pagamento parcial ou total em dinheiro o sistema irá fazer o lançamento. Caso marcada como não, o pagamento ficará pendente na finalização da venda.

### Como funciona «Abastece Aí Digitado» em «Abastece Aí Digitado (Conecta)»?

Abaixo seguem os fluxos do Abastece Aí com a digitação do número do pedido.

### Como funciona «Pagamento total em Dinheiro» em «Abastece Aí Digitado (Conecta)»?

Abaixo segue a rotina do pagamento feito integralmente em dinheiro e o lançamento no webPosto PDV.
A seguir o cliente irá seguir o fluxo abaixo no app Abastece Aí.
Agora, o operador irá informar o número do pedido no webPosto PDV.
Na sequência irá aparecer uma tela de conferência, basta verificar e clicar em Confirma - [F10]
Agora é só finalizar a venda em Confirma - [F10]

### Como funciona «Pagamento Dinheiro e Saldo» em «Abastece Aí Digitado (Conecta)»?

Abaixo segue a rotina do pagamento feito parcialmente em dinheiro e utilizando o Saldo do app e o lançamento no webPosto PDV.
A seguir o cliente irá seguir o fluxo abaixo no app Abastece Aí.
Agora, o operador irá informar o número do pedido no webPosto PDV.
Na sequência irá aparecer uma tela de conferência, basta verificar e clicar em Confirma - [F10]
Agora é só finalizar a venda em Confirma - [F10]

### Como funciona «Pagamento total com o Saldo» em «Abastece Aí Digitado (Conecta)»?

Abaixo segue a rotina do pagamento feito integralmente em Saldo do cliente no app e o lançamento no webPosto PDV.
A seguir o cliente irá seguir o fluxo abaixo no app Abastece Aí.
Agora, o operador irá informar o número do pedido no webPosto PDV.

### Como funciona «Funcionamento no webPostoPay» em «Abastece Aí Digitado (Conecta)»?

Para o funcionamento correto do Abastece Aí no Pay, é necessário desabilitar as chaves a seguir:
[PDV-Permite Pagamento com CashBack] = NÃO [PDV-Permite Lançar CashBack manual] = NÃO [PDV-Utiliza campanha de CashBack] = NÃO
Para habilitar a função no webPosto Pay basta marcar a chave destacada abaixo como SIM. [Pay - Permite efetuar pagamento com o Abastece Aí] = SIM
Após ter feito as configurações aparecerá a opção na tela de seleção de prazos e nela a modalidade habilitada.

### Como funciona a integração «Abastece Aí QrCode (Conecta)» com o webPosto?

É necessário estar com a administradora Abastece Aí configurada, conforme mostrado no Abastece Aí Digitado (Conecta)
Verificar a adesão ao Conecta e o vínculo de produtos em Aceite (Conecta)

### Como configurar «Abastece Aí QrCode (Conecta)»?

Para o funcionamento correto do Abastece Aí no Pay, é necessário desabilitar as chaves a seguir:
[PDV-Permite Pagamento com CashBack] = NÃO [PDV-Permite Lançar CashBack manual] = NÃO [PDV-Utiliza campanha de CashBack] = NÃO
Após realizado as configurações, vá em Cadastro>PDV>Configurações e habilite a seguinte chave:
[Pay - Permite efetuar pagamento com o Abastece Aí QrCode] = SIM

### Como funciona «Funcionamento no Pay» em «Abastece Aí QrCode (Conecta)»?

Após ter feito as configurações aparecerá a opção na tela de seleção de prazos e nela a modalidade habilitada.

### Como funciona «Funcionamento no PDV» em «Abastece Aí QrCode (Conecta)»?

O pagamento pelo Abastece Aí QrCode só pode ser totalmente com o saldo do App.
Ao finalizar a venda, basta selecionar o tipo abasteceAí QrCode [F3]
Após selecionado será exibido o QrCode a ser escaneado.
No aplicativo, será seguido o seguinte fluxo pelo cliente Abastecer>Pagar com QrCode e fazer a leitura do QRCode exibido no PDV.

### Como funciona a integração «Pró-Frotas (Conecta)» com o webPosto?

Verificar a adesão ao Aceite (Conecta) e o Vínculo de Produtos (Conecta)

### Como configurar «Pró-Frotas (Conecta)»?

É necessário criar uma Administradora do tipo Cartão de Crédito com a descrição PRO FROTAS com a flag Administradora PDV Móvel marcada e configurada como PROFROTAS.
Cadastro de PDVDentro do Cadastro de PDV deverá ser selecionado qual Componente este PDV pertence, inclusive para os PDV do tipo Mobile (Pay).
Só serão aceitos produtos com códigos ANP da seguinte lista:
- Diesel S-500 Comum: 820101012 420102004 820101008 420103001 420106002 820101015
- Diesel S-10 Comum: 420106001 820101034 820101031 420105001
- Gasolina Comum: 320101001 320102001
- Etanol Comum: 810101001
- Diesel S-500 Aditivado: 420102005 820101009 820101016 820101013 420103002
- Diesel S-10 Aditivado: 820101033
- Gasolina Aditivada: 320102002
- Etanol Aditivado: 810101002
- Gasolina OctaPro: 320102003

### Como funciona «Funcionamento» em «Pró-Frotas (Conecta)»?

O cliente irá seguir o fluxo abaixo no app Pró-Frotas.
Ao chegar na tela do Número do Pedido e Código do Abastecimento, o cliente deverá informar estes números ao Operador do webPosto PDV.
O webPosto PDV irá comunicar com o Pró-Frotas.
Na sequência irá trocar o documento fiscal para emissão de NFe e ao clicar em [Ok] irá também identificar o cliente conforme as imagens abaixo.
A venda será concluída no webPosto PDV.

### Como configurar «Pró-Frotas (Conecta)» (Configuração chaves no Cadastro de PDV)?

A integração com o Portal do Pró Frotas no quesito de atualização dos combustíveis será realizada com a configuração da chave: “ ProFrotas-Atualizar preço automatico ” com Valor para “SIM”, neste caso, na primeira venda realizada do dia, todos os preços de combustíveis serão atualizados.
Atentar-se para o código ANP no cadastro do produto.
Caso houver um prazo diferente para a Administradora Pró-Frotas deverá ser configurado na chave: “ ProFrotas-Prazo Padrão “.
Para liberação de utilização no webPostoPay, se faz necessário configurar a chave: “Pay permite utilizar profrotas “ com o Valor para “SIM”.
Para restringir a chave PDV-Formas Tipo Pagamento Permitidos(em branco Permite Todas), a nomenclatura utilizada no campo de Valor: “ PRO FROTAS “.

### Como funciona «Integração com Arla» em «Pró-Frotas (Conecta)»?

Para habilitar a venda de Arla via Pró Frotas, além de realizar o vínculo do produto é necessário selecionar o tipo: ARLA_BALDE ou ARLA_GRANEL no campo Descrição Pro Frotas.

### Como funciona «Envio de preço negociado (Pró-Frotas)» em «Pró-Frotas (Conecta)»?

Para realizar a integração do preço negociado de um cliente que utiliza o Pró-Frotas, deverá associar o mesmo a uma tabela de preço no webPosto vinculada a um prazo específico que possua a flag “Enviar preço Pró-Frotas” marcada.
O envio para o portal do Pró-Frotas obedece a rotina de uma vez ao dia a partir das 6 horas da manhã.

### Não encontrou o que queria?

Acesse o site do pró-Frotas e saiba mais, ou entre em contato com o suporte Quality.
https://www.profrotas.com.br/sobre/

### Como funciona a integração «Clube Vip (Conecta)» com o webPosto?

O vinculo pode ser efetuado precisa estar cadastrado no portal conforme imagem abaixo:

### Como funciona a integração «Jet Oil (Conecta)» com o webPosto?

Atenção!
Verificar a adesão ao Conecta e o vínculo de produtos em Aceite (Conecta)
Verificar se o webPostoPDV está com uma versão recente disponível no nosso FTP
Atenção!
Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como funciona «Cadastro de PDV no Retaguarda» em «Jet Oil (Conecta)»?

O Cadastro de PDV deverá ser do tipo Troca de Óleo e o componente Jet Oil.

### Como funciona «Fluxo de atendimento no Indicar» em «Jet Oil (Conecta)»?

As trocas de óleo Jet Oil utilizam o app Indicar para organizar e apresentar os filtros e lubrificantes corretos para cada marca e modelo de carro (mais informações https://indicarjetoil.com.br/)
https://youtu.be/xoC_y56x2QY
Utilizando a integração Jet Oil no webPostoPDV
Após finalizar a ordem de serviço no app Indicar Jet Oil, para importar no webPostoPDV basta pressionar o atalho Ctrl + L do Jet Oil ou clicar no botão OS Jet Oil no menu Outros ( F6) e informar a placa do veículo.
A importação da OS do Jet Oil poderá ser realizada também no PDV e componente do tipo pista.
Após informar a placa o sistema irá trazer o Id, a Data e o Valor da ordem de serviço.
Depois da confirmação, os itens da ordem de serviço serão carregados para a tela de venda, após isso basta fechar ( F10), informar a forma de pagamento e emitir o cupom fiscal.
Caso necessite incluir abastecimento, basta selecionar o abastecimento pendente que irá compor a cesta.
Também é possível realizar a inclusão de produtos de bazar ( F11).

### Como funciona «Utilizando a integração Jet Oil no webPostoPAY» em «Jet Oil (Conecta)»?

Após finalizar a ordem de serviço no app Indicar Jet Oil, para importar no webPostoPAY basta selecionar a opção de Produtos, selecionar Ordem de Serviço Jet Oil e informar a placa do veículo.
Após informar a placa o sistema irá trazer o Id, a Data e o Valor da ordem de serviço.
Depois da confirmação, os itens da ordem de serviço serão carregados para a tela de venda, após isso basta finalizar, informar a forma de pagamento e emitir o cupom fiscal OU poderá incluir produtos de bazar.

### Como funciona «Carga de Produtos» em «Jet Oil (Conecta)»?

Os produtos só irão estar disponíveis no app Indicar quando estiverem vinculados.
Se forem trabalhar com estoque negativo, a flag dentro do cadastro de produtos, na aba de estoque, precisa estar marcada.
Qualquer atualização do produto, como vínculo, preço, estoque será atualizado no app Indicar em d+1. Caso necessite a atualização de imediato, no Jet Oil existe uma forma de forçar a sincronização clicando no botão Enviar Carga de Produtos dentro do menu Outros ( F6) no webpostoPDV.

### Como funciona «Bloqueio de Venda» em «Jet Oil (Conecta)»?

No PDV de componente do tipo Jet Oil só poderão ser vendidos os produtos que estiverem vinculados.

### Como funciona a integração «Oferta é Sua (Conecta)» com o webPosto?

A integração com o Oferta é Sua irá permitir que o posto consiga aderir as promoções com execução automática no fechamento da venda, com as validações de suas regras, para obtenção de descontos e/ou benefícios aos seus clientes, gerando uma experiência diferenciada.
Requisitos técnicos sobre versão para funcionamento: webPostoPDV: 25.06.5.1 ou superior Serviço do webPostoPay: 25.6.1 ou superior App do webPostoPay: 25.6.1 ou superior

### Como configurar «Oferta é Sua (Conecta)»?

As configurações necessárias para ativação da integração já perpassam com as existentes, onde a adesão ao Conecta é o primeiro passo:
Aceite (Conecta)
No cadastro do PDV estar selecionado o tipo de componente:
Configurações (Conecta)
Nas configurações do PDV, a chave “Permite informar CPF para pontuar no KmVantagens” definida para “SIM” em ambos os tipos webPostoPDV e webPostoPAY:
Km de Vantagens (Conecta)

### Como funciona «Habilitação para funcionamento (Oferta é Sua - Conecta)» em «Oferta é Sua (Conecta)»?

Somente estarão habilitados os postos que forem autorizados pelo Conecta.
Então, caso estejam atualizados, webPostoPDV e webPostoPAY, e mesmo assim a rotina conforme o fluxo de atendimento não estiver sendo apresentada, deverá abrir um chamado com o Conecta e somente após, com o suporte do webPosto para validação.

### Como funciona «Fluxo de atendimento (Oferta é Sua - Conecta)» em «Oferta é Sua (Conecta)»?

O funcionamento da rotina do Oferta é Sua compreende:
1) A inserção do CPF do cliente ao iniciar o fechamento da venda;
1.1) E caso não possua cadastro do KMV, será necessário inserir o número telefone celular, com DDD e sem zero a esquerda, do mesmo.
Exemplos:
27987654321
2787654321
2) Depois deste procedimento, será realizada uma comunicação com o Conecta para verificar as promoções disponíveis para o CPF em relação ao respectivo posto.
3) Ao selecionar uma promoção, será aplicado o desconto diretamente no produto compatível com suas regras.

### Quais são exemplos práticos de «Oferta é Sua (Conecta)»?

webPosto - Oferta é Sua - PDV Fixo - 2025.07.07.mp4

### Quais são exemplos práticos de «Oferta é Sua (Conecta)» (Exemplo no webPostoPAY)?

webPosto - Oferta é Sua - PDV Móvel - 2025.07.07.mp4

### Como funciona «Relatório para visualização das vendas com desconto (Oferta é Sua - Conecta)» em «Oferta é Sua (Conecta)»?

Para identificar as vendas em que foi aplicado desconto por meio do “Oferta é sua”, deve-se utilizar o relatório de Cupons por Período.
Nesse relatório, é possível aplicar o filtro na flag Integração, selecionando a opção “Voucher Conecta”. Dessa forma, serão exibidas todas as vendas em que houve aplicação de desconto do 'Oferta é Sua' dentro do período informado.
Layouts: Tipo: Sintético Agrupado por: Com Desconto, Integração > Voucher Conecta
Também é possível gerar o relatório no modo Analítico, que apresenta informações mais detalhadas do cupom, como, por exemplo: prazo, valor unitário, tipo de combustível da venda e o horário exato em que a transação foi realizada.

### Como funciona a integração «Resumo de Conferência (Conecta)» com o webPosto?

Este resumo serve com auxílio para uma rápida conferência das configurações realizadas, não dispensando a leitura de toda a base de conhecimento disponível do Conecta.

### Como funciona «Checklist Conecta» em «Resumo de Conferência (Conecta)»?

1.1 - Habilitar módulo (Irá carregar a base de produtos, realizar os vínculos automáticos e disponibilizar os componentes para serem configurados no cadastro do PDV, exceto se não retornar nenhum componente, neste caso, deverá entrar em contato com o consultor(a) do posto).
1.2 - Integrado ao Conecta (Realizado pela Quality, liberando todos os produtos/serviços e as devidas integrações).
1.3 - Atualizar Informações dos Produtos (Ao vincular um produto/kit, irá atualizar automaticamente conforme base: "Descrição", "Descrição Resumida", "Grupo" e "Sub Grupo Nível 1").
1.4 - Preço Base Pró-Frotas (Definirá qual preço será enviado para alteração no portal do Pró-Frotas).
1.5 - AmPm e Jet Oil (Um dos critérios para a integração é a ativação dos contratos realizado via solicitação para a Quality).
2.1 - Componente (Definir qual o tipo de PDV, liberando assim os produtos/serviços da integração).
2.2 - Chaves disponíveis no PDV:
a) PAY-Permite informar CPF para pontuar no KmVantagens b) Permite enviar apenas um único produto na cesta Abastece Aí c) Permite lançamento automático em dinheiro AbasteceAí d) ProFrotas-Atualizar preço automático e) ProFrotas-Prazo Padrão
2.3 - Chaves disponíveis no PAY:
a) PAY -Permite informar CPF para pontuar no KmVantagens ao fin b) Pay permite utilizar profrotas c) Pay-Permite efetuar pagamento com AbasteceAí QrCpde d) Pay-Permite efetuar pagamento com o AbasteceAí e) Pay-Permite efetuar pagamento com o AbasteceAí PIX f) Pay-Permite resgate avulso KMV g) Permite enviar apenas um único produto na cesta Abastece Aí h) Permite lançamento automático em dinheiro AbasteceAí i) ProFrotas-Prazo Padrão
3.1 - Administradoras:
a) Marcar a flag: "Usar PDV Movel". b) Escrever no campo "Administradora PDV Móvel" a nomenclatura: "ABASTECE_AI". c) Selecionar o "Tipo Administradora" como "Carteira Digital".
Obs.: mesmo que for somente PDV Fixo, deverá seguir as configurações acima.

### Como funciona a integração «Conciliação KMV Abastece Aí (Conecta)» com o webPosto?

Localização: Retaguarda > Cadastros > Administradoras > Cadastro > EDI
É necessário realizar as configurações do EDI nas administradoras correlatas, selecionando as opções:
Gestora = “ABASTECE AI”
Adquirente = “Abastece aí”
E Administradora = “ABASTECE_AI”.
O campo “Tipo Administradora” precisa estar selecionado como “Carteira Digital”.

### Como funciona «Arquivo da Conciliação do KMV Abastece Aí» em «Conciliação KMV Abastece Aí (Conecta)»?

A conciliação do KMV é realizada via importação de arquivo no formato “csv” gerado no portal do KMV, conforme o link: https://parceiroskmv.com.br/conciliacao
Na aba de “Conciliação”, deverá selecionar o CNPJ, mês correspondente e baixar o relatório.
O arquivo gerado não pode ser aberto e salvo. Qualquer atualização irá impossibilitar a importação.

### Como funciona «Fluxo da Conciliação KMV Abastece Aí» em «Conciliação KMV Abastece Aí (Conecta)»?

Localização: Retaguarda > Financeiro > Cartão > Conciliar > Vendas
Deverá acessar a localização conforme imagem abaixo, para abrir a janela de “Conciliação de Cartão”.
Nesta janela, no campo de “Conciliação”, deverá selecionar a opção “Abastece Ai”.
Nesta mesma janela, após a importação, irá apresentar as transações, exceto as que forem em “Dinheiro”.
O filtro ideal para confirmar a importação completa do arquivo é utilizar por “Data de Movimento”, incluindo o mês correspondente ao selecionado na geração do arquivo no portal do KMV.
Para conciliar com maior efetividade, somente as transações realizadas após a atualização da versão do webPostoPDV e webPostoPay (serviço e app).
As colunas do arquivo de importação não podem conter caracteres especiais e devem seguir o padrão do arquivo. Os campos obrigatórios para importação do arquivo são: CNPJ;Status da Transação; Código da Transação; Meio de Pagamento; Data; Hora; Data Previsão de Repasse; Valor da Compra; Valor a Receber; Taxa da Transação; Crédito Recebido; e Conta.
As transações realizadas selecionando a opção “Dinheiro” no app do KMV, serão lançadas como “Despesas”.
Localização: Retaguarda > Financeiro > Cartão > Conciliar > Recebimentos
A data do lançamento será correspondente a “Data Previsão de Repasse” que consta no arquivo.

### O que mostra o relatório «Relatórios (Conecta)» e como gerá-lo?

É necessário realizar a configuração da permissão do Perfil do usuário para disponibilizar a consulta de relatórios.

### Como acessar «Relatórios (Conecta)»?

No menu de relatórios disponíveis, consta disponibilizado um grupo próprio com a nomenclatura.
Podendo realizar a função de “Pesquisar” para localizar em todos os relatórios.

### Como funciona «Relatório Vendas por Negócio do Caixa (Conecta)» em «Relatórios (Conecta)»?

O relatório de vendas por negócio do caixa possui em sua estrutura a coluna “Negócio”, essencial para validação ampla de todos os tipos. Em seu cabeçalho, irá retornar o tipo de negócio escolhido no filtro.
O seu detalhamento será da venda cupom a cupom relacionado ao vínculo dos produtos.

### Como funciona «Relatório Vendas por Resumo de Vendas (Conecta)» em «Relatórios (Conecta)»?

O relatório de resumo de vendas é referente a análise de todas as vendas ocorridas nos PDVs selecionados apenas com o componente “Am/Pm”. Vendas realizadas em PDVs selecionados com outros componentes não retornarão neste relatório.
O seu detalhamento é o agrupamento das vendas de acordo com o vínculo dos produtos.
As opções disponíveis para Filtro são:
1. Período (Inicial e Final);
2. Tipo (Sintético ou Analítico);
3. Agrupamento (Grupo ou Fabricante);
4. Negócio (Conveniência, Pista e/ou Troca de Óleo).
Layouts:
Tipo: Sintético Agrupado por: Grupo
Tipo: Sintético Agrupado por: Fabricante
Tipo: Analítico Agrupado por: Grupo
Tipo: Analítico Agrupado por: Fabricante

### Como funciona «Relatório para visualização das vendas com desconto (Oferta é Sua - Conecta)» em «Relatórios (Conecta)»?

Para identificar as vendas em que foi aplicado desconto por meio do “Oferta é sua”, deve-se utilizar o relatório de Cupons por Período.
Nesse relatório, é possível aplicar o filtro na flag Integração, selecionando a opção “Voucher Conecta”. Dessa forma, serão exibidas todas as vendas em que houve aplicação de desconto do 'Oferta é Sua' dentro do período informado.
Layouts:
Tipo: Sintético Agrupado por: Com Desconto, Integração > Voucher Conecta
Também é possível gerar o relatório no modo Analítico, que apresenta informações mais detalhadas do cupom, como, por exemplo: prazo, valor unitário, tipo de combustível da venda e o horário exato em que a transação foi realizada.

### Como funciona «Exportar relatório para Excel (Conecta)» em «Relatórios (Conecta)»?

Um dos modelos mais utilizados na conferência das informações apresentadas nos relatórios é a utilização da função de “Exportar para Excel”.

### Como funciona a integração «Epay» com o webPosto?

Integração Epay para produtos pré-pagos como o Cartão Presente. No sistema webPosto é possível consultar o saldo do Cartão Presente bem como realizar recarga.

### Como funciona «Cadastro de PDV» em «Epay»?

O primeiro passo para funcionar a Integração é inserir as informações obtidas com a Epay conforme a lista abaixo, nos campos de Configuração no Cadastro de PDV no Retaguarda.
[PDV-epay Usuário] [PDV-epay Senha] [PDV-epay Terminal ID]

### Como funciona «Consultar Status» em «Epay»?

A Integração Epay - [Cartão Presente] fica no Menu Outros - [F6], e ao clicar há Status - [1] ou Recarga de Cartão - [2].
Digite o Código do cartão clique em Confirma - [F10] e na sequência irá aparecer as informações do cartão com o Saldo.

### Como funciona «Recarga de Cartão» em «Epay»?

Para realizar uma Recarga de Cartão siga os passos abaixo. O Primeiro passo é selecionar a opção Recarga de Cartão - [2]
Digitar o código do cartão conforme abaixo:
Digite o valor.
Está feita a Recarga.
Ao realizar uma recarga o sistema vai lançar um serviço e vai realizar uma entrada no valor de dinheiro.

### Como funciona a integração «Petrobras (Vibra)» com o webPosto?

- BR Mania
- Motor de Promoções (BR Mania)
- Premmia (BR Mania)
- Premmia (Pista)
- Premmia (Pontuação WebPostoPay)
- Relatórios BR Mania
- Vídeos resumidos de Promoções e Premmia (BR Mania)

### Como funciona a integração «BR Mania» com o webPosto?

O primeiro passo a ser realizado para iniciar a integração é definir o “Tipo” de cada “Grupo” cadastrado no webPosto, onde as opções são: Pista, Conveniência, Troca de Óleo ou Lava Jato.
Localização: Retaguarda > Cadastros > Grupos > Cadastro > Dados >Tipo

### Como funciona «Integração (BR Mania)» em «BR Mania»?

Para realizar a integração do sistema webPosto com a BR Mania, vá em Administração > Integrações > Token Integração > Código Br Mania.
O campo Código Br Mania deve ser preenchido com o ZRBM fornecido pela própria BR Mania.
Após preenchido o código ZBRM, é necessário fechar o sistema e abrir de novo para liberar o menu “BR Mania” em “Configurações”.

### Como funciona «Sincronizar Produtos (BR Mania)» em «BR Mania»?

Assim que for preenchido o código ZRBM, no cadastro de Filial, o menu BR Mania, em configurações, estará liberado, precisando validar apenas a permissão do perfil localizada em Administração > Permissão > Selecionar o Perfil > Vínculo > Br Conveniência.
Clicando em [Sincronizar com Br Conveniência], deverá incluir uma data retroativa para retornar todos os produtos e combos/promoções da base da BR Mania, como por exemplo: 01/01/1990.
Aguarde a finalização da carga, mas caso demore mais que alguns minutos, feche a janela da BR Mania, abra novamente e clique em consultar.
O sistema irá trazer os produtos, combos e promoções que estão cadastrados e liberados na BR Mania.
A lista de Combos/Promoções consta em uma segunda janela, separada dos produtos.

### Como configurar «BR Mania»?

Na coluna [Produto] refere-se aos vínculos com o código dos produtos do webPosto.
Se estiver preenchido com o fundo em branco, quer dizer que o produto está vinculado. Se o fundo for laranja é uma sugestão de vínculo. Lembrando que, para o sistema realizar alguma sugestão de vínculos, a flag [Sugerir vínculos] deve estar marcada.
Não é possível realizar a sugestão de vínculos para os combos/promoções.
Para vincular um produto manualmente, basta ir na coluna “Produto” e clicar em “ ”.
Então pesquisar o produto na base do webPosto e clicar em confirmar, voltando assim para a tela anterior e então clicando em “Salvar”.

### Como funciona «Vínculo de Produtos por Cadastro de Produtos (BR Mania)» em «BR Mania»?

Por dentro do Cadastro de Produtos seguirá o mesmo processo, abrindo a janela da BR Mania para a pesquisa dos códigos, precisando validar apenas a permissão do perfil localizada em Administração > Permissão > Selecionar o Perfil > Cadastro > Produto > Manipular Br Vibra.
Caso esqueça de realizar o vínculo, ao salvar o cadastro do produto, irá ser verificado automaticamente se o código de barras possui na base da BR Mania e vinculará.
Se a flag “Atualiza informações dos Produtos” estiver marcada, ao realizar o vínculo manualmente, irá alterar os seguintes campos:
Descrição, Descrição Resumida, Grupo e Sub Grupo Nível 1
Localização: Retaguarda > Administração > Integrações > Token Integração > Br - Vibra
Quanto a um produto que não for localizado na base da BR Mania após ter realizado corretamente a sincronização dos produtos, precisa então cadastrar como posição livre.
Na aba de Cadastros > Produtos, é possível localizar a coluna [BR], aonde retorna quais os produtos que estão ou não vinculados.
Onde [Falso] são os produtos não vinculados e [VERDADEIRO] são os que possuem vínculos.
Selecionando com o botão direto do mouse em cima na nomenclatura da coluna [BR], é possível identificar a opção de [Rodapé], que cria uma linha no campo inferior.
Nesta linha no campo inferior, clicando com o botão direito do mouse, é possível selecionar a opção de [Contar], que irá retornar o saldo total da coluna [BR].

### Como funciona «Cadastro e Vínculo de Combos/Promoções (BR Mania)» em «BR Mania»?

A condição para realizar o cadastro e vínculo de um código de combo/promoção na BR Mania é que os insumos necessários precisam estar vinculados aos código de produtos.
A estrutura de um combo/promoção perpassa os grupos de produtos no qual, pelo menos um insumo de cada grupo esteja vinculado.
Se no momento do cadastro do combo/promoção, apenas um insumo está vinculado, somente este irá compor e disponibilizado no momento da venda.
Podendo ser realizado por Configurações > Br Mania:
09.01 - retaguarda - configurações - br mania - cadastro combo.mp4
Ou por Cadastros > Produtos:
09.02 - retaguarda - cadastros - produtos - cadastro - cadastro combo.mp4.mp4
Para adicionar um novo insumo a um produto kit já vinculado a um código de combo/promoção,, será necessário vincular o insumo pendente, retirar o vínculo do combo/promoção em “Configurações > BR Mania > Combos/Promoções” e depois vincular novamente por dentro do cadastro de produtos em “Cadastros > Produtos > Produto > BR - Vibra > Vincular com Br Mania”.
09.03 - retaguarda - cadastros - produtos - cadastro - adicionar insumo cadastro combo.mp4.mp4

### Como funciona «Relatórios (BR Mania)» em «BR Mania»?

Nos relatórios de “Vendas por período" é possível agrupar as vendas por “BR”, assim o sistema irá retornar com a informação se a aquele produto que foi vendido possui vínculo ou não com a BR Mania.

### Como funciona «Solicitação ao Comercial (BR Mania)» em «BR Mania»?

Após a finalização dos vínculos dos produtos, deverá entrar em contato com o Comercial solicitando a ativação da integração com a BR Mania somente no dia que for iniciar as vendas no webPosto, sendo possível confirmar em Administração > Filial > Integração.
Ativada a integração, iniciará o bloqueio dos produtos não vinculados no PDV.

### Como funciona a integração «Motor de Promoções (BR Mania)» com o webPosto?

A integração com o Motor de Promoções irá permitir que lojas franqueadas da BR Mania realize a comunicação no PDV dos produtos lançados para verificação se compõem as promoções configuradas em seu portal e caso localize, irá aplicar os respectivos descontos.
É de responsabilidade da integradora o treinamento e suporte do seu respectivo portal.
Esta integração não abrange a rotina do Premmia do tipo Resgate.
Requisitos técnicos sobre versão para funcionamento: Retaguarda: 25.1.1. ou superior PDV: 25.03.5.2 ou superior Integra: 25.01.5.2 ou superior

### Como funciona «Solicitação ao Comercial (Motor de Promoções)» em «Motor de Promoções (BR Mania)»?

Localização: Retaguarda > Administração > Sistema > Integrações > Integração
A ativação da integração é realizada pelo comercial do webPosto, sendo requisito entrar em contato para liberar o módulo.
Após confirmada a liberação, é possível realizar a verificação no Retaguarda:

### Como configurar «Motor de Promoções (BR Mania)»?

Localização: Retaguarda > Administração > Sistema > Integrações > Token Integração > Motor de Promoções
Para a comunicação ser realizada, é necessário definir com as informações abaixo:
Onde, para o campo da URL Motor:
https://promo-brmania.napse.global:8888/engine/evaluate?request=
E quanto ao campo Company ID:
brmania
Caso não ocorra o preenchimento dos campos conforme descrito acima, irá apresentar a mensagem no PDV:
webposto - pdv - motor de promocoes - token integracao vazios.mp4

### Como configurar «Motor de Promoções (BR Mania)» (Configurações do PDV (Motor de Promoções))?

Localização: Retaguarda > Cadastros > Setores > PDV > Cadastro > Configuração
As configurações para utilização são definidas por cada PDV.
É necessário habilitar a chave " PDV - Utiliza integração Motor de Promoções " para " SIM ".
E poderá definir o tempo que as notificações das promoções ficarão disponibilizadas na tela, com a chave " PDV - Tempo(segundos) da Notificação do Motor de Promoções ".

### Como configurar «Motor de Promoções (BR Mania)» (Configuração do Produto (Motor de Promoções))?

Localização: Retaguarda > Cadastros > Produtos > Produtos > Cadastro > BR - Vibra
O código enviado para verificação se existe promoção correlacionada ao produto é o que consta no vínculo com a BR Mania.
Se houver dúvidas quanto a um produto que não está aplicando o desconto de uma promoção, mesmo já distribuído no portal da integradora, poderá utilizar o material de apoio para consultar quais eans estão compostos. https://qualityautomacao.atlassian.net/wiki/spaces/webPosto/pages/800161803/Encartes+de+Combos+Promo+es+BR+Mania?atl_f=PAGETREE

### Como funciona «Fluxo de Atendimento no webPostoPDV (Motor de Promoções)» em «Motor de Promoções (BR Mania)»?

A cada produto lançado para a venda será realizada a comunicação com a integradora, validando o código do vínculo da BR Mania e aplicando o desconto diretamente no produto que atenda o critério de quantidade.
Também irão aparecer notificações na tela se o produto lançado pertence a alguma promoção que ainda não foi aplicado o desconto.

### Quais são exemplos práticos de «Motor de Promoções (BR Mania)»?

1) Lançamentos de produtos de duas promoções distintas:
webposto - pdv - motor de promocoes - fluxo atendimento.mp4
1.1) Produto: 00015 - Preço Unitário: R$ 13,99
1.2) Produto: 00016 - Preço Unitário: R$ 14,99
1.3) Resultado:
Produto: 00015 - Preço Unitário: R$ 9,99
Produto: 00016 - Preço Unitário: R$ 5,99
E as notificações de sugestões de promoções com 6 ou 12 unidades do item 00016.
2) Lançamentos de 6 unidades do mesmo produto (00016) com três promoções cadastradas:
webposto - pdv - motor de promocoes - fluxo atendimento - 6 unidades.mp4
2.1) Resultado:
Produto: 00016 - Preço Unitário: R$ 5,49
3) Exemplos com áudio:
3.1) Promoções composta do mesmo produto:
webposto - brmania - motor de promocoes - cerveja 1, 6 ou 12 - 2025.03.24.mp4
3.2) Promoções composta por produtos distintos:
webposto - brmania - motor de promocoes - coxinha+refrigerante - 2025.03.24.mp4

### Como funciona «Retorno de Erros (Motor de Promoções)» em «Motor de Promoções (BR Mania)»?

Se houver algum erro na comunicação com a integradora, será apresentada uma mensagem ao usuário com o código ACK conforme tabela disponibilizada em formato xlsx do arquivo:
webposto - pdv - motor de promocoes - mensagem erro - codigo ack.mp4

### Como funciona a integração «Premmia (BR Mania)» com o webPosto?

Este manual tem como objetivo mostrar as Configurações necessárias no webPosto e o funcionamento da Integração com o app Premmia na loja de conveniência BR Mania.
Mais informações em: https://www.petrobraspremmia.com.br/home
A partir da versão do PDV 25.07.5.1, a localização da opção do Premmia está no ícone “Fidelidade”.

### Como funciona «Cadastro de Administradoras (Premmia BR Mania)» em «Premmia (BR Mania)»?

Localização: Retaguarda > Cadastros > Administradoras > Cadastro > Dados
Para identificação correta das transações do app Premmia é necessário configurar no cadastro de Administradoras o tipo “Carteira Digital” e em Administradora PDV Móvel incluir a seguinte nomenclatura:
PREMMIA

### Como funciona «Cadastro de PDV (Premmia BR Mania)» em «Premmia (BR Mania)»?

Localização: Retaguarda > Cadastros > PDV > Cadastro > Configuração
Para utilizar o Premmia no PDV necessita configurar a chave “PREMMIA - Código parceiro” com o código ZBRM (Código BR Mania), o mesmo utilizado em Administração > Integrações.
O campo “Código Premmia” é para utilização da integração na Pista.
BR Mania
Para realizar a pontuação avulsa, uma das chaves abaixo deverão ser configuradas para “SIM”.
PDV-Permite informar o código de fidelidade no inicio da Venda
ou
PDV-Permite informar o código de fidelidade no fim da Venda

### Como funciona «Pagamento e Pontuação no webPostoPDV (Premmia BR Mania)» em «Premmia (BR Mania)»?

Para disponibilizar o método de pagamento Premmia na BR Mania, após inserir os produtos, ao “Fechar venda (F10)”, deverá selecionar a forma de pagamento “Carteira Digital - Y” e o tipo “27 - Premmia”.
O cliente irá realizar o pagamento, podendo ser pela leitura do QRcode ou digitar o código manualmente gerado no cabeçalho.
03 - pdv - brmania - premmia - pagamento produto.mp4
Na pontuação avulsa, deverá ser digitado o CPF do cliente.
04 - pdv - brmania - premmia - pontuação avulsa.mp4

### Como acessar «Premmia (BR Mania)»?

Com os pontos acumulados no Premmia, é possível ter acesso aos Benefícios e Resgates de ofertas. https://prd.premmia.com.br/conheca-o-programa.html Acesso ao menu Premmia para utilizar " Benefícios " e " Resgate ":
No PDV, ao clicar com o botão do mouse direito na parte direita, irá abrir um Menu, onde existe a opção "Venda" e depois "Premmia".
Ou, utilizar a barra de menu no canto inferior (F2) e selecionar o ícone “Premmia”.

### Como funciona «Função Resgate no webPostoPDV (Premmia BR Mania)» em «Premmia (BR Mania)»?

A utilização do “ Resgate ” está condicionada ao cadastro e vínculo de um produto kit ao código de combo/promoção da BR Mania, no qual possuem o código Premmia em sua estrutura.
BR Mania
07.01 - retaguarda - configurações - br mania - cadastro combo premmia.mp4
Ou por Cadastros > Produtos:
07.02 - retaguarda - cadastros - produtos - cadastro - cadastro combo premmia.mp4
No PDV, ao selecionar a opção de “ Resgate ”, irá apresentar quais estão disponíveis de acordo com o período da promoção no Premmia, onde, com o vínculo configurado corretamente, irá retornar o produto cadastrado no webPosto ao selecionar um resgate.
Sendo necessário, identificar o cliente pelo CPF para prosseguir com o processo, clicando no canto superior do carrinho de produtos ou utilizando o atalho com F12.
Então, ao “Fechar venda (F10)”, deverá selecionar a forma de pagamento “Carteira Digital - Y” e o tipo “27 - Premmia”.
O cliente irá realizar a transação, podendo ser pela leitura do QRcode ou digitar o código manualmente gerado no cabeçalho.
05.03 - pdv - brmania - premmia - resgate 01.mp4
O retorno das opções disponíveis é do próprio Premmia e relacionado a vigência da promoção.
Se não estiver cadastrado e vinculado ao código da promoção, irá apresentar a mensagem:
“Produto Premmia não encontrado!”, juntamente com o código que necessita ser verificado no retaguarda.
05.04 - pdv - brmania - premmia - resgate - produto não encontrado.mp4

### Como funciona «Função Benefício no webPostoPDV (Premmia BR Mania)» em «Premmia (BR Mania)»?

A utilização do “ Benefícios ” está condicionada ao cadastro e vínculo de um produto ao código de produto da BR Mania, diferente do tipo “Resgate”, não existe a necessidade de cadastrar um produto kit e vincular a um código de combo/promoção.
BR Mania
Podendo ser realizado por Configurações > Br Mania:
08.01 - retaguarda - configurações - br mania - vínculo produto benefício.mp4
Ou por Cadastros > Produtos:
08.02 - retaguarda - cadastros - produtos - cadastro - vínculo produto benefício.mp4
No PDV, ao selecionar a opção de “ Benefícios ”, será necessário digitar o CPF do cliente para realizar a consulta junto ao Premmia e verificar a existência de disponibilidade.
Então, irá apresentar quais estão disponíveis de acordo com o Premmia, onde, com o vínculo configurado corretamente, irá retornar o produto cadastrado no webPosto ao selecionar um benefício.
Sendo necessário, identificar o cliente pelo CPF para prosseguir com o processo, clicando no canto superior do carrinho de produtos ou utilizando o atalho com F12.
Então, ao “Fechar venda (F10)”, deverá selecionar a forma de pagamento “Carteira Digital - Y” e o tipo “27 - Premmia”.
O cliente irá realizar a transação, podendo ser pela leitura do QRcode ou digitar o código manualmente gerado no cabeçalho.
09.01 - pdv - brmania - premmia - benefícios.mp4
Somente serão apresentadas as opções se o CPF tiver disponível de acordo com o próprio Premmia. Se não houver, será apresentada a mensagem: “Premmia - Nenhum Benefício encontrado”.
O cliente pode consultar no próprio app do Premmia quais estão disponíveis.
E atualmente, o webPosto só está homologado quanto ao tipo “Consumo/Queima”, ou seja, vinculado a um código de produto da BR Mania.

### Como funciona «Cliente não identificado no webPostoPDV (Premmia BR Mania)» em «Premmia (BR Mania)»?

Se não for identificado o cliente com seu respectivo CPF nas opções de “Benefícios” ou “Resgate”, será apresentada a mensagem:
“Premmia - O Cliente deve ser informado…”
10.01 - pdv - brmania - premmia - resgate - cliente não identificado.mp4

### Como funciona a integração «Premmia (Pista)» com o webPosto?

Este manual tem como objetivo mostrar as Configurações necessárias no webPosto e o funcionamento da Integração com o app Premmia para pagamentos.
Quanto as informações relacionadas internamente no Premmia, deverá realizar o contato com a própria Vibra.
https://www.petrobraspremmia.com.br/home
https://cn.vibraenergia.com.br/premmia/revendedor/login

### Como configurar «Premmia (Pista)»?

É necessária a liberação do contrato pelo setor Comercial.
O processo de integração é através do código fornecido pela própria Vibra, onde deverá ser preenchido no Retaguarda em Administração > Integrações > Token Integração > Código Premmia.
O código a ser utilizado é o que consta apresentado no portal do revendedor.

### Como funciona «Vínculo dos Produtos (Premmia Pista)» em «Premmia (Pista)»?

Somente será possível realizar transações pelo app Premmia dos produtos que estiverem vinculados no Retaguarda em Cadastros > Produtos > BR - Vibra.
A permissão que precisa ser liberada para realizar o vínculo é “ Manipular Br Vibra ”, localizada em Administração > Permissão > Selecionar o Perfil > Cadastro > Produto.

### Como funciona «Cadastro de Administradoras (Premmia Pista)» em «Premmia (Pista)»?

Para identificação correta das transações do app Premmia é necessário configurar em Administradora PDV Móvel as seguintes nomenclaturas:
PREMMIA CARTEIRA
PREMMIA MERCADO_PAGO_CARTEIRA
PREMMIA MERCADO_PAGO_CREDITO
PREMMIA MERCADO_PAGO_PIX
PREMMIA VALE
PREMMIA DESCONTO_CUPOM
Para que sejam identificadas em uma única administradora dois tipos diferentes de recebimento, basta incluir as nomenclaturas separadas por ponto e vírgula.
PREMMIA CARTEIRA; PREMMIA MERCADO_PAGO_CARTEIRA
Quanto aos valores do PREMMIA CAMPANHA_DESCONTO, os mesmos serão apresentados como desconto diretamente no abastecimento.

### Como configurar «Premmia (Pista)» (Configurações do PDV (Premmia Pista))?

Localização: Retaguarda > Cadastros > PDV > Cadastro > Configuração
Para realizar a pontuação, uma das chaves abaixo deverão ser configuradas para “ SIM ”.
PDV-Permite informar o código de fidelidade no inicio da Venda
ou
PDV-Permite informar o código de fidelidade no fim da Venda
Apresentando assim, uma janela para realizar a inserção do CPF.
Não é possível bloquear a forma de pagamento selecionada pelo cliente no app, no entanto, é possível bloquear o prazo, impedindo dar a baixa do abastecimento com a finalização da venda.
Necessita configurar a chave do PDV:
PDV-Tipo prazo abastecimento pré-pago permitido
Poderá utilizar no campo “Valor” as nomenclaturas: “DINHEIRO” ou “CARTÃO.

### Como funciona «Instalação do Serviço (Premmia Pista)» em «Premmia (Pista)»?

Faça o download do atualizador mais recente presente no FTP através do link a seguir:
http://arquivo.qualityautomacao.com.br/PDV/Versoes/webPostoPDV/
Marque apenas o serviço Serviço Premmia e efetue a instalação.
Será criado um ícone de configuração na área de trabalho.
Para acessar e realizar a instalação e configuração do serviço, abrir o campo de Propriedades do atalho e inserir no final do diretório localizado em Destino a nomenclatura precedida de espaço: “ CONFIG”.
Ao clicar pela primeira vez será necessário apontar o IP, Porta e Nome do Banco na Configuração do Banco de Dados.
Clique em Instalar Serviço e após em Iniciar Serviço.
Após iniciar o serviço do Premmia, é necessário abrir um chamado na Quality solicitando a integração junto ao Premmia.
No chamado, devem ser encaminhadas as seguintes informações:
- CNPJ do cliente;
- Log do serviço, coletado após aproximadamente 30 minutos de execução do serviço.
Importante: o serviço do Premmia deve estar atualizado para a última versão disponível no FTP, sendo a versão mínima aceita a 26.6.5.1.
O prazo máximo para conclusão da integração é de 3 dias úteis, considerando o processo realizado pelo Premmia.
No configurador do serviço, para que o acúmulo da pontuação no campo de fidelidade seja realizado, deverá estar marcada a flag: “Enviar Vendas Premmia”.

### Como funciona «Fluxo no App (Premmia Pista)» em «Premmia (Pista)»?

A integração com o webPosto é pela nova experiência do Premmia, onde lança o código do bico no app.
08-00 - premmia - app - codigo bomba.mp4
Se o posto estiver na antiga forma de pagamento, onde não digita o código do bico, mas sim o da bomba, se faz necessário entrar em contato com o Premmia para solicitar a nova experiência.

### Como funciona «Fluxo de Atendimento no webPostoPDV (Premmia Pista)» em «Premmia (Pista)»?

Quando um abastecimento for pago utilizando o Premmia, irá aparecer na coluna Pré Pago em Abastecimentos Pendentes com as classificações de identificações do PREMMIA.
Após selecionar o abastecimento e Fechar venda (F10), será lançado automaticamente a forma de pagamento transacionada.
Vídeo resumido da finalização com o pagamento já associado via PDV.
FLUXO VIA PDV PREMMIA..mp4

### Como funciona a integração «Premmia (Pontuação WebPostoPay)» com o webPosto?

O Premmia é o programa de fidelidade da rede de postos Petrobras. Você se cadastra, acumula pontos sempre que consumir nos postos participantes. Essa integração permite que ao efetuar o pagamento, peça o CPF do cliente e envia ao programa Premmia.
Esta função está habilitada para as máquinas da Cielo e GetNet (para habilitar a LIO é necessário entrar em contato com o suporte da Cielo)
Com a nova integração, é possível realizar a pontuação por qualquer adquirente.
Premmia (Pista)

### Como funciona «Cadastro» em «Premmia (Pontuação WebPostoPay)»?

Dentro do cadastro de funcionários terá que ser preenchido o código Premmia.

### Como configurar «Premmia (Pontuação WebPostoPay)»?

Para maquininhas da GetNet há a opção de ativar a chave [PAY-Define se utiliza premmia GETNET] = SIM.
Ao ativar a chave, quando efetuar o pagamento no Pay, irá pedir o CPF, para pontuar no Premmia.

### O que mostra o relatório «Relatórios BR Mania» e como gerá-lo?

A versão do Retaguarda deverá estar na 24.10.1 ou superior.

### Quais permissões são necessárias para «Relatórios BR Mania»?

É necessário realizar a configuração da permissão do Perfil do usuário para disponibilizar a consulta de relatórios da BR Mania.
Localização: Retaguarda > Administração > Permissão > Permissões > Perfil >Relatório > BR Mania

### Como acessar «Relatórios BR Mania»?

No menu de relatórios disponíveis, consta disponibilizado um grupo próprio com a nomenclatura BR Mania.
Localização: Retaguarda > Relatórios > BR Mania
Podendo realizar a função de “Pesquisar” para localizar em todos os relatórios.

### Como funciona «Relatório Vendas por Estrutura Mercadológica (BR Mania)» em «Relatórios BR Mania»?

O relatório de vendas por estrutura mercadológica está relacionado a base da BR Mania, onde são classificados por Categoria e Subcategoria.
As informações que retornam servem principalmente para validação da integração das vendas dos itens:
1. Tipo de Setor enviado;
2. Código de Produto vinculado;
3. Código do Kit vinculado.

### Quais filtros posso usar em «Relatórios BR Mania»?

Tipo Data: Fiscal (data emissão documento fiscal) ou Movimento (data realização da venda).
Data Inicial e Final: Campos com opções de digitação manual ou seleção via calendário.
Hora Inicial e Final: Opção para refinar ainda mais a busca.
Tipo Relatório: Sintético (resumido) ou Analítico (detalhado).
Setor: Categorizado pela BR Mania com as opções de Loja (L) ou Pista (P).
Vinculado: Se o produto está vinculado a um código de produto da BR Mania, disponibilizado por três opções (Ambos, Sim ou Não).
Agrupamento: Irá definir como serão disponibilizadas as informações. É possível selecionar por Subcategoria (opção que permite um maior detalhamento), por Categoria (ainda detalhado, mas resumindo a estrutura) ou por Data (para validação geral).
Ordenamento: Disponível apenas para o tipo de relatório analítico, irá ordenar os dados dentro de cada agrupamento selecionado. As opções são por Participação (do menor para o maior), por Data (do menor para o maior), por Produto (de A a Z) ou por Setor (de A a Z).

### O que significa cada campo de «Relatórios BR Mania»?

Cabeçalho
Categoria: Consta no código de produto vinculado da BR Mania. Produto sem vínculo será apresentado como “SEM VINCULO”.
Subcategoria: Consta no código de produto vinculado da BR Mania. Produto sem vínculo será apresentado como “SEM VINCULO”.
Data: Informação de acordo com o período selecionado.
Colunas
Ref.: Código de referência do produto no webPosto;
Produto: Descrição do produto no webPosto;
Cód. BR Mania: Código de referência da BR Mania, será disponibilizado se o produto estiver vinculado;
Desc. BR Mania: Descrição do produto na BR Mania;
Kit. BR Mania: Código de referência da BR Mania, será disponibilizado se a venda do produto for de origem de um produto tipo kit no webPosto e que esteja vinculado;
Setor: Informação do tipo de setor que é enviado, sendo L para Loja e P para Pista;
Data: Será apresentada a data relacionada ao tipo Fiscal ou Movimento;
Doc.: Número do documento fiscal emitido;
Quant.: Quantidade vendida de cada produto no tipo Analítico. No Sintético irá retornar a quantidade baseada no Agrupamento selecionado.
Pr. unit. (R$): Preço unitário líquido de cada produto;
Acrésc. (R$): Acréscimo total da venda do produto;
Desc. (R$): Desconto total da venda do produto;
Valor. (R$): Valor líquido total da venda do produto no tipo Analítico. No Sintético irá retornar a quantidade baseada no Agrupamento selecionado.
Part. (%): Participação da venda do produto no respectivo documento fiscal em relação ao total geral do relatório no tipo Analítico. No Sintético irá retornar a quantidade baseada no Agrupamento selecionado.

### Como funciona «Layouts» em «Relatórios BR Mania»?

Tipo: Analítico Agrupado por: Subcategoria Descrição: detalhado por cabeçalho cada tipo de Subcategoria e sua respectiva Categoria.
Tipo: Analítico Agrupado por: Categoria Descrição: detalhado por cabeçalho apenas a Categoria.
Tipo: Analítico Agrupado por: Data Descrição: detalhado por cabeçalho a Data de acordo com o período inicial e final selecionado.
Tipo: Sintético Agrupado por: Subcategoria Descrição: A apresentação da Subcategoria será na segunda coluna antecipada pela coluna da Categoria e os respectivos valores.
Tipo: Sintético Agrupado por: Categoria Descrição: Será apresentado apenas a coluna da Categoria e os respectivos valores.
Tipo: Sintético Agrupado por: Data Descrição: Será apresentado apenas a coluna da Data e os respectivos valores.

### Que cuidados devo ter com «Relatórios BR Mania»?

1. Produto que não retorna o código de produto da BR Mania. Este cenário refere-se que o produto não está vinculado, sendo necessário executar o procedimento conforme base de conhecimento: BR Mania BR Mania
2. Produto que não retorna o código de kit da BR Mania. Existem duas opções neste caso: 2.1. A principal causa é a falta de vínculo do produto kit ao código de kit da BR Mania, sendo necessário executar o procedimento conforme base de conhecimento: BR Mania 2.2. Outra opção, relacionado a casos em exceções, onde a venda não é realizada pelo código do kit cadastrado, mas incluindo a quantidade individualmente. Sendo assim, não é possível computar.
3. Validações sobre produto kit. 3.1. É possível validar de forma geral, todos os produtos kits que não estão vinculados ao código da BR Mania, filtrando pelo tipo “Falso” a coluna “BR” na aba de Cadastro de Produto. Localização: Retaguarda > Cadastros > Produtos
3.2. E validar também a quantidade vendida de cada produto kit no relatório “Vendas Kits por Período”. Localização: Retaguarda > Relatórios > Pesquisar
Ainda está em desenvolvimento o relatório próprio para as transações do Premmia, no entanto, para o tipo “Resgate” é necessário estar vinculado a um código kit, identificado neste relatório. Quanto ao tipo “Benefício”, o valor do item vendido será apresentado como R$ 0,01.

### Como funciona a integração «Vídeos resumidos de Promoções e Premmia (BR Mania)» com o webPosto?

Este manual tem como objetivo de disponibilizar vídeos resumidos para demostrar a vinculação de produtos e combos para utilização das Promoções e do Premmia do tipo Benefício e Resgate nas lojas BR Mania.
Não é critério para dispensar a leitura de toda a base de conhecimento disponível da integração com a BR Mania:
BR Mania
Premmia (BR Mania)
Motor de Promoções (BR Mania)

### Como funciona «Vincular produtos e promoções no retaguarda (BR Mania)» em «Vídeos resumidos de Promoções e Premmia (BR Mania)»?

webposto - brmania - vinculo produtos e promocoes - premmia e motor - 2025.06.16.mp4

### Como funciona «Rotina de promoções cadastradas no retaguarda (BR Mania)» em «Vídeos resumidos de Promoções e Premmia (BR Mania)»?

webposto - brmania - codigo lamina encarte - 2025.06.16.mp4

### Como funciona «Rotina do Premmia Benefício (BR Mania)» em «Vídeos resumidos de Promoções e Premmia (BR Mania)»?

webposto - brmania - premmia - beneficio - 2025.06.16.mp4

### Como funciona «Rotina do Premmia Resgate (BR Mania)» em «Vídeos resumidos de Promoções e Premmia (BR Mania)»?

webposto - brmania - premmia - resgate - 2025.06.16.mp4

### Como funciona «Rotina de promoções com o Motor de Promoções (BR Mania)» em «Vídeos resumidos de Promoções e Premmia (BR Mania)»?

webposto - brmania - motor de promocoes - cerveja 1, 6 ou 12 - 2025.03.24.mp4

### Como funciona a integração «Cofres» com o webPosto?

Baixe o SetupServicos.exe em Serviços e após faça a instalação do Serviço [webPostoCofrePreco]

### Como configurar «Cofres»?

Preencha as informações das Chaves do grupo COFRE.
[Cofre-Chave de acesso] = Senha de acesso ao site [Cofre-Número terminal] = Terminal é o número do serial no site [Cofre-Usuário] = Usuário do Site [Cofre-Integração com Cofre] = Sim [Cofre-Modelo Cofre] = Preencha com o MODELO do COFRE

### Como funciona a integração «Integração de Cofres» com o webPosto?

Principais Configurações para Integração com COFRES
COFRE_MODELO: PENTASIS COFRE_USUARIO: COFRE_CHAVE_ACESSO: COFRE_TERMINAL:
COFRE_MODELO: BRINKS COFRE_USUARIO: COFRE_CHAVE_ACESSO: COFRE_TERMINAL:
COFRE_MODELO: PROTEGE COFRE_USUARIO: COFRE_CHAVE_ACESSO: COFRE_TERMINAL:
COFRE_MODELO: GUNNEBO COFRE_USUARIO: COFRE_CHAVE_ACESSO:
COFRE_MODELO: SAFEINTEL COFRE_USUARIO: COFRE_CHAVE_ACESSO: (MD5) COFRE_TERMINAL:
COFRE_MODELO: MAXI COFRE_USUARIO: COFRE_CHAVE_ACESSO: COFRE_TERMINAL:
COFRE_MODELO: ADVANCE COFRE_USUARIO: COFRE_CHAVE_ACESSO: COFRE_TERMINAL:
COFRE_MODELO: PERTO COFRE_USUARIO: COFRE_CHAVE_ACESSO: COFRE_TERMINAL:
COFRE_MODELO: PROSEGUR COFRE_INTEGRACAO COM COFRE: SIM COFRE_NUMERO TERMINAL: COFRE_SANGRIA AUTOMATICA:
Realizadas as configurações o sistema já está operando com o cofre registrando depósitos e sangrias.
Observação: a chave de acesso a ser preenchida nas chaves de configuração do PDV é a senha do portal do cofre utilizado.
- Marcas de Cofres Homologados
- PERTO: PENTASIS; PRIME
- SAFEINTEL: GUNNEBO; BRINKS
- PROTEGE: MAXI; ADVANCE
- SMARTSAFE: PROSEGUR

### Como configurar «Integração de Cofres»?

O processo de comunicação que informa os registros dos depósitos e demais eventos segue uma padronização de protocolo específico que é utilizado como base para todo envio de informação por parte do PertoTrap. A conexão do PertoTrap utilizará como padrão a porta 6010 e usa como base para troca de informações o protocolo TCP.
Na tela existem 3 opções, onde:
- Ativar serviço de eventos: Ativa o serviço de eventos se opção estiver marcada. Por padrão o serviço de eventos não vem habilitado;
- IP: Endereço IP ao qual PertoTrap irá se conectar para o envio de eventos;
- Porta: Porta a qual fará a conexão.
- Requisitos o serviço de eventos depende de uma estrutura de rede adequada para seu correto funcionamento. Certifique-se através do comando ping que o PertoTrap e o servidor responsável pelo recebimento dos eventos estejam se “enxergando” na rede. Para isso, execute um ping do servidor para o PertoTrap e vice-versa. No sistema profiler do PertoTrap existe uma opção onde pode ser enviado um comando ping. Também se torna necessário um servidor para receber os eventos do cofre.

### Como configurar «Integração de Cofres» (Configuração do PuTTY)?

Download Porta: 22 Usuário(Padrão): profiler Senha(Padrão): 4dmin Após clicar em [Open] a sequência dos menus será 4, 11 e 3.

### Como funciona «Cofre BRINKS» em «Integração de Cofres»?

Criando acesso ao Portal BRINKS
Primeiro passo para configurar o cofre Brinks e ter o acesso ao Portal.
Será necessário que o cliente entre em contato com o suporte BRINKS e solicite o cadastro. O acesso é de propriedade do cliente, portanto é necessário que ele o disponibilize para configurar a integração com o webPosto.

### Como configurar «Integração de Cofres» (Itens necessários para configurar no webPosto)?

USUÁRIO e SENHA (Mesmos que utilizam para acesso)
A Senha é alterada a cada 15 dias.
TERMINAL - Cada CNPJ conta com um número de terminal, mesmo sendo uma rede de postos. Para ter acesso, ao fazer login no site estará disponível no ambiente do cliente com o nome serial conforme figura abaixo.

### Como funciona «Cofre Protege» em «Integração de Cofres»?

1- Solicitar a liberação do IP externo do posto diretamente com a Protege.
2- Configurar os dados de usuário, senha e numero de terminal que a Protege envia para o cliente, dentro das configurações do PDV(grupo Cofre). (esse usuário e senha não é o mesmo que entra no Portal da Protege).
3- Configurar a Referencia Integração Cofre no cadastro de funcionário.
4- Instalar o serviço do cofre e fazer a configuração padrão.

### Como funciona «Vinculando Funcionários do Cofre no Sistema» em «Integração de Cofres»?

Após iniciar o serviço, caso tenha movimentações disponíveis para acesso na plataforma, essas serão capturadas e inseridas na tabela [DEPOSITO_COFRE], assim como todas as movimentações realizadas após a instalação. É indispensável localizar a coluna [dec_ds_ref_funcionario] e capturar os usuários disponíveis.
Preencha a informação coletada no Cadastro de Funcionários, em [Config. PDV] conforme abaixo:
É recomendado marcar a opção [Utiliza para Sangria no PDV]somente para a Conta que irá integrar com o cofre.

### Como funciona «Cofre SmartSafe» em «Integração de Cofres»?

Preencher o modelo do cofre como SMARTSAFE nas chaves de configurações do PDV.
Dentro do cadastro de funcionário no webPosto, é importante incluir a referência do funcionário.

### Como funciona a integração «Ticketlog» com o webPosto?

Integração com o TicketLog, app de gestão de frota, controle de gastos.

### Como configurar «Ticketlog»?

O Primeiro passo é acessar o cadastro de Integrações em Administração na aba TicketLog e preencher com os dados do cadastro do cliente junto à TicketLog, as credenciais são obtidas por e-mail.
Obs.: inserir as credenciais de produção, as abaixo são de homologação (apenas para demonstração/teste).

### Como funciona «Cadastro de Administradoras» em «Ticketlog»?

Após isso, é necessário ir em Cadastro de Administradoras e marcar a opção Integracao TicketLog e inserir o número do estabelecimento informado pela TicketLog.

### Como funciona «Uso no PDV» em «Ticketlog»?

Feito isso, já é possível realizar a venda no PDV utilizando a administradora TicketLog.
Há outra opção no menu Consulta [F5], conforme o procedimento abaixo:
Acessando a integração TicketLog no PDV, basta preencher o número de autorização da transação, o sistema irá trazer automaticamente os dados do cliente. Esse cliente precisa estarcadastrado no retaguarda, se não o sistema não libera a opção de abrir a venda - [F10].
Para utilizar o Cadastrar - [F6],deverá ser configurada a chave abaixo com o Valor SIM.
Logo em seguida, clique em Abrir Venda [F10] para que o PDV exiba a tela de vendas. Selecione o abastecimento desejado e finalize a venda normalmente. Nesse momento, o sistema alterará automaticamente o tipo de emissão para NF-e. Importante: para que o processo funcione corretamente, a emissão fiscal deve estar configurada como NF-e.
Nas filiais em que a Recolha de Notas está ativa na Ticketlog, e com todas as configurações anteriores devidamente realizadas, o sistema fará a validação no momento da venda. Caso o recebimento seja efetuado por meio da administradora Ticketlog, o webPosto PDV permitirá apenas a emissão de NF-e.
Se por algum motivo, caso falhe na comunicação, e o sistema não envie as vendas corretamente, basta acessar o cadastro de filial, na aba [TicketLog] e clicar em [Sincronizar NFes] que o sistema fará uma “sincronização forçada”. Obs.: inserir as credenciais de produção, as abaixo são de homologação (apenas para demonstração/teste).

### Como funciona «Integração de Preços» em «Ticketlog»?

Marque a chave [PDV-Realizar integração de preços TicketLog] com o Valor [SIM] para sincronizar os preços com a API da TicketLog, e clique em [Salvar]
Após toda a configuração o cliente terá no seu portal de Parceiro TicketLog os preços atualizados conforme os preços do sistema webPosto.

### Como funciona «Tabela de Correspondência» em «Ticketlog»?

Abaixo temos uma tabela de correspondência do nome do produto dentro do sistema webPosto (cadastro de Produto LMC) e o nome utilizado pela TicketLog.
- GASOLINA: GASOLINA COMUM
- ETANOL: ETANOL
- ETANOL ADITIVADO: ETANOL ADITIVADO
- DIESEL: DIESEL
- GNV: GAS NATURAL
- DIESEL ADITIVADO: DIESEL S-10 COMUM
- GASOLINA ADITIVADA: GASOLINA ADITIVADA

### Como funciona a integração «Ame Digital» com o webPosto?

Integração com a carteira digital Ame, aceitando como pagamento e recebimento

### Como funciona «Capturando token» em «Ame Digital»?

Primeiro passo é capturar o token no site do AME, basta acessar o link a seguir: https://minhaconta.amedigital.com
Após efetuar acesso, clique na aba Integração > Gerar Token
Com o token em mãos, agora é hora de configurar o PDV.

### Como funciona «Configurando o webPostoPDV» em «Ame Digital»?

A configuração do PDV é feita no retaguarda, basta acessar o menu Cadastro > PDV, na aba configurações, configurar as seguintes chaves:
[AME - Utiliza integração AME] = SIM [AME - Id do cliente] = INSERIR O VALOR DO APPLICATION KEY [AME - Senha do cliente] = INSERIR O VALOR DO APPLICATION TOKEN

### Como funciona «Cadastro de Administradoras» em «Ame Digital»?

É necessário efetuar um cadastro de administradora de cartão, marcando a opção [Administradora PDV Móvel] e selecionando a opção [AME]. E Tipo de Cartão como Carteira Digital.

### Como funciona «Venda do Ame no webPosto PDV» em «Ame Digital»?

Basta efetuar a venda no webPostoPDV com AME, é necessário selecionar a opção Carteira Digital e depois é só ler o QRCode.

### Como funciona a integração «Troca de arquivos com o Lubrax + System (Inforlub) e CheckApp» com o webPosto?

Funcionalidade para importar as Ordens de Serviço da Troca de Óleo nas vendas para dar baixa no pagamento e gerar o cupom.
Esta integração via troca de arquivos também funciona para o CheckAPP

### Como configurar «Troca de arquivos com o Lubrax + System (Inforlub) e CheckApp»?

Ir em Cadastros de Grupos e Marcar a opção Exportar INFORLUB .
Na Configuração do PDV, Buscar ou Filtrar INFORLUB, onde serão configurados os caminhos dos arquivos.

### Como configurar «Troca de arquivos com o Lubrax + System (Inforlub) e CheckApp» (Configuração no Inforlub)?

O Aplicativo “Configurador Inforlub” precisa ser instalado pela própria Inforlub, a solicitação de instalação é realizada pelo cliente.
Achar o atalho do Configurador do Inforlub e abrir.
Entrar em Integração, e configurar as pastas de onde é salvo os arquivos do Inforlub, e escolher a opção de sincronizar em intervalos de tempo. Em Configuração do Sistema > Integração.
Depois de fazer as configurações é necessário fechar o Inforlub e entrar novamente (para salvar as alterações) e exportar o arquivo no PDV [Shift] + [E].
E vincular o produto no Inforlub equivale ao produto no Quality. Os produtos na cor vermelha não estão associados e os na cor preta estão associados.
Após associar os produtos saia do Inforlub e entre novamente (para salvar as alterações e conferir). Pronto, dessa forma a integração está completa.

### Como funciona «Funcionamento no webPostoPDV» em «Troca de arquivos com o Lubrax + System (Inforlub) e CheckApp»?

No PDV utiliza os atalhos [Shift] + [E] para exportar os produtos e [Shift] + [I] para importar as Ordens de Serviço da Troca de Óleo.
Ao utilizar [Shift] + [E] para exportar os produtos o seguinte aviso aparecerá:
Ao pressionar [Shift] + [I] para importar as Ordens de Serviço da Troca de Óleo, aparecerá a tela abaixo com as ordens a serem importadas. Ao selecionar o arquivo da Ordem de Serviço(OS) e clicar em [Importa] ou [F10],os itens irão para a tela de venda para dar baixa no pagamento e gerar o cupom.
ATENÇÃO! 1- Certificar que os códigos de barras dos produtos estão atualizados no Retaguarda para facilitar os vínculos no Integrador Inforlub. 2 - No Configurador Inforlub os caminhos são ao contrário dos caminhos configurados nas Chaves do PDV.

### Como configurar «Troca de arquivos com o Lubrax + System (Inforlub) e CheckApp» (Configurações para o CheckApp)?

Acesso o caminho:
C:\CheckApp\MONITOR CHECKAPP\config\application.YML
E abra o arquivo application.YML
Configure os caminhos para a exportação de preços do webPosto.
Configure o caminho de importação das ordens no webPostoPDV.
Após configurar a importação e exportação, abra o webPostoPDV e gerar a exportação dos produtos, após isso abrir o arquivo Monitor-CheckApp-1.0.ja r no seguinte caminho para integrar os produtos C:\CheckApp\MONITOR CHECKAPP.

### Como funciona a integração «Integração com Duchas» com o webPosto?

Atualmente o sistema webPosto está integrando com as Duchas Gunnebo, Companytec e EVO.

### Como funciona «Integração com a Ducha Gunnebo» em «Integração com Duchas»?

O Primeiro passo é criar um produto do Tipo Serviço, marcar a opção Ducha e informar o valor de venda por minuto.

### Como funciona «Funcionamento no webPosto PDV» em «Integração com Duchas»?

Dentro do menu Lançamentos ( F3) estará habilitado a opção Ducha ( Ctrl + J).
Preencha o Produto, Minutos, Forma de Recebimento e o Banheiro.
Após confirmar o sistema irá imprimir o comprovante abaixo:

### Como funciona «Integração com a Ducha Companytech» em «Integração com Duchas»?

O primeiro passo é preencher as chaves de configuração do PDV.
O valor da Chave “Ducha-Porta Automação” deve ser “888”

### Como funciona «Funcionamento do webPosto PDV» em «Integração com Duchas»?

Dentro do menu Lançamentos ( F3) estará habilitado a opção Ducha ( Ctrl + J).

### Como funciona «Integração com a Ducha EVO» em «Integração com Duchas»?

A integração com a EVO (Central de Banhos EVO) é feita pela API da EVO. Ao liberar uma ducha, o PDV envia a solicitação para a EVO, recebe a senha de acesso e imprime na impressora não fiscal um comprovante com a Senha e o Tempo de uso. Não é preciso liberar a ducha manualmente no aplicativo da EVO.
Versão: integração com a EVO disponível a partir do PDV-23.03.

### Como configurar «Integração com Duchas»?

O primeiro passo é preencher as chaves de configuração do PDV em Cadastros > PDV, aba Configuração (filtre a Descrição por “ducha”), com os dados fornecidos pela EVO:
- Ducha-PDV Utiliza Ducha: SIM. Habilita a ducha no PDV.
- Ducha-Modelo da Ducha: EVO.
- Ducha-IP Automação: Endereço (IP ou domínio) do servidor da EVO, informado pela EVO.
- Ducha-Chave de acesso: Chave (token) de acesso ao ambiente EVO, informada pela EVO.
- Ducha-Porta Automação: Porta de comunicação, somente se a EVO informar uma. Pode ficar vazia quando o endereço já é um domínio.
Se a chave Ducha-PDV Utiliza Ducha estiver como NÃO ou a chave Ducha-Modelo da Ducha estiver vazia, o PDV não se comunica com a ducha e não imprime o comprovante de ducha. As chaves Ducha-Usuario e Ducha-Tempo de acionamento (segundos) não são usadas pela EVO.
Também é necessário um produto do Tipo Serviço com a opção Ducha marcada, o mesmo cadastro usado na Gunnebo.
Antes de usar a ducha no caixa, confira também:
- Em Transações Financeiras, um plano de contas vinculado à transação Ducha. Sem esse vínculo, o PDV informa que falta plano de contas para ducha.
- A permissão de Lançamento de serviço para o operador do caixa.
- A impressora não fiscal do caixa e o acesso do PDV ao servidor da EVO.
- Se o cadastro do produto e as chaves de configuração já chegaram ao PDV.

### Como funciona «Funcionamento do webPosto PDV» em «Integração com Duchas» (Funcionamento do webPosto PDV)?

1. Dentro do menu Lançamentos ( F3), acesse a opção Ducha ( Ctrl + J).
2. Selecione o Produto e informe os Minutos. Operador, Data movto, Turno e PDV já vêm preenchidos. O campo Banheiro não é usado pela EVO e pode ficar em branco. O PDV calcula o valor pelo preço por minuto do produto. Por exemplo, 10 minutos a R$ 2,00 por minuto totalizam R$ 20,00.
3. Selecione a forma de recebimento ( Dinheiro, Cartão ou Transferência) e clique em Confirma – F10. Para cartão ou transferência, preencha a tela de recebimento quando ela abrir. O PDV recebe a senha da EVO e imprime o comprovante.
Após confirmar, o sistema irá imprimir o comprovante abaixo, com a Senha gerada pela EVO e o Tempo em minutos. O cliente usa a senha no equipamento da ducha.
Se o comprovante sair sem a linha Senha, o PDV não conseguiu se comunicar com a EVO. Confira as chaves Ducha-IP Automação, Ducha-Porta Automação e Ducha-Chave de acesso e se o servidor da EVO está acessível. No log do PDV, procure por EvoBusiness.IncluirDucha: a mensagem O tempo limite da operacao foi atingido indica falha de comunicação.

### Como funciona a integração «Selcon» com o webPosto?

Integração que permite importação de produtos, facilitando a contabilidade e estoque do posto.

### Como funciona «Integração (Selcon)» em «Selcon»?

Para realizar a integração do sistema webPosto com a Selcon, vá em Administração > Filial > Selcon.
O IBM Selcon deve ser preenchido com o IBM fornecido pela Shell (mesmo IBM que dá acesso ao site da Raízen). Se a flag [Atualizar Informações dos Produtos] estiver marcada, além do código de barras, o sistema também vai atualizar a descrição e grupo de produto de acordo com o cadastro da Selcon.
Após preenchido o IBM, é necessário fechar o sistema e abrir de novo para liberar o menu Selcon.

### Como funciona «Sincronizar Produtos (Selcon)» em «Selcon»?

Assim que for preenchido o IBMSelcon, no cadastro de Filial, o menu Selcon, em configurações, estará liberado.
Clicando em [Sincronizar com Selcon], o sistema irá trazer da Raízen todos os produtos cadastrados. Importante: Faça isso apenas depois de se certificar que recebeu a carga full, liberada pela Shell.
O sistema irá trazer os produtos, combos e promoções que estão que estão cadastrados e liberados na Raízen.
A lista de Combos/Promoções consta em uma segunda janela, separada dos produtos.

### Como configurar «Selcon»?

Na coluna [Produto] mostrará os produtos já vinculados no webPosto.
Se o fundo estiver branco, quer dizer que o produto está vinculado e fundo laranja é uma sugestão de vínculo.
Se a caixa estiver vazia, quer dizer que não tem produto vinculado no webPosto e o sistema não encontrou nenhuma sugestão de vínculos. Lembrando que, para o sistema dar alguma sugestão de vínculos, a flag [Sugerir vínculos] deve estar marcada.
Para cadastrar determinado produto da Raízen no Webposto, basta selecionar o produto e clicar em “ ”.
Na tela de pesquisa de produto, pode ser feita a busca de um produto do webPosto para que seja vinculado com o produto Selcon, ou pode ser cadastrado um novo produto, clicando no botão [Cadastrar].
Ao cadastrar um novo produto, pela tela de sincronização da Selcon, o sistema já vai preencher automaticamente com o código de barras que está cadastrado na Selcon.
Também irá retornar as informações do vínculo do produto.
Quanto cadastrar um novo produto do tipo kit [Combos/Promoções], irá seguir o mesmo passo a passo.
Dentro do cadastro de produtos, o tipo irá retornar como [Kit] e estará disponível a aba de [Insumos].
Nesta aba de [Insumos], é possível visualizar quais os produtos que compõem o [Kit] e se irá ser destacado no momento da venda. Só irá retornar os produtos [insumos] que estejam vinculados na Selcon.
No campo de Código de Barras, irá retornar o código do Combo/Promoção.
Na aba da Selcon, as informações do vínculo do produto do tipo [Kit].
Os Combos/Promoções que possuírem [Insumos] que sejam variáveis, irão retornar todos os que possuem vínculos e é no momento da venda que deverá ser feito a escolha do produto.

### Como funciona «Vínculo de Produtos pelo Cadastro (Selcon)» em «Selcon»?

Na aba de Cadastros > Produtos, é possível localizar a coluna [Selcon], aonde retorna quais os produtos que estão ou não vinculados.
Selecionando com o botão direto do mouse em cima na nomenclatura da coluna [Selcon], é possível identificar a opção de [Rodapé], que cria uma linha no campo inferior.
Nesta linha no campo inferior, clicando com o botão direito do mouse, é possível selecionar a opção de [Contar], que irá retornar o saldo total da coluna [Selcon].
Realizando o filtro na coluna [Selcon] para [Falso], é possível verificar a quantidade de produtos que não possuem vínculos.
A verificação para produtos do tipo [Kit], é possível realizando o mesmo passo a passo, mas selecionando no filtro o “tipo”. Abaixo segue um exemplo de verificação dos que estão vinculados.

### Como funciona «Demonstrações de Vínculo de Produtos (Selcon)» em «Selcon»?

Por dentro do Cadastro de Produtos, na aba [Selcon], ao selecionar [Vincular com Selcon], é possível pesquisar pelo código de barras e realizar o vínculo.
Se a descrição do produto for a mesma que consta no cadastro da Selcon, ao selecionar [Vincular com Selcon] irá abrir a janela com sugestão da pesquisa.
Pelo caminho de Configurações > Selcon, é possível realizar o vínculo sem a necessidade de abrir toda vez o cadastro completo do produto.
Criação de combo e vinculo com a Selcon só funciona se todos os insumos do combo estiverem vinculados na filial e consequentemente esses insumos estejam vinculados com a selcon

### Como funciona «Relatórios (Selcon)» em «Selcon»?

O webPosto traz duas opções de relatórios para controle dos produtos com vínculo Selcon que estão sendo vendidos.
Nos relatórios de “Vendas por período" é possível agrupar as vendas por “Selcon”, assim o sistema irá retornar com a informação se a aquele produto que foi vendido possui vínculo com a Selcon ou não, ficando mais fácil o controle e cumprimento do percentual de vendas junto a Shell.
Outro relatório disponível é específico para análise Selcon: [Relatórios -> Selcon -> Vendas por Estrutura Mercadológica], nele é possível identificar o código do produto no WebPosto relacionado com o que consta vinculado e os produtos sem vínculos e sua relação percentual.

### Como funciona «Reenvio de vendas Selcon» em «Selcon»?

Caso seja encontrada divergência nas vendas dos produtos e solicitado pela Selcon, é possível realizar o reenvio de um período onde foi encontrado o erro. Para isso acesse o menu “Utilitários”, “Reenvio de vendas” Selecione o período, clique em “Consultar”, “Marcar Todos” e no botão “Reenviar”.
Caso o erro persista entre em contato com a equipe de Integrações.

### Como funciona a integração «Shell Box (Loja)» com o webPosto?

O Shell Box é uma aplicação onde o cliente paga sem contato, participa automaticamente das promoções vigentes e tem benefícios.
Mais informações em:
https://www.shell.com.br/motoristas/promocoes-e-campanhas/app-shell-box.html
Este manual tem como objetivo mostrar as Configurações necessárias no webPosto e o funcionamento da Integração com o app Shell Box no webPosto PDV Conveniência.
Esta integração não necessita de liberação do Comercial ou Suporte da Quality.

### Como funciona «Cadastro de Administradoras (Shell Box Loja)» em «Shell Box (Loja)»?

Para identificação correta das transações do app Shell Box na Loja, é necessário configurar em Administradora PDV Móvel a seguinte nomenclatura: SHELL_BOX

### Como configurar «Shell Box (Loja)»?

É necessário informar duas chaves de Configuração associadas ao Shell Box, em Cadastros > PDV > Configuração.
ShellBox-Ativo com o Valor =SIM ShellBox-Token Shell Box com o Token (6 dígitos) ShellBox-IBM Shell Box (6 dígitos)
Atenção! As informações de IBM e Token(código disponibilizado fisicamente) são fornecidas pelo próprio Shell Box, sendo necessário abrir um chamado na Shell para realizar a integração: https://www.conexaoshell.com.br/login

### Como funciona «Funcionamento no webPosto PDV» em «Shell Box (Loja)»?

Para finalizar uma venda utilizando a integração após Fechar Venda (F10) aparecerá a opção Shell - (S).
Neste momento o usuário deverá aguardar o cliente concluir o pagamento pelo APP.

### Como funciona «Pagamento integral pelo APP utilizando cartão de crédito» em «Shell Box (Loja)»?

O pagamento é feito integralmente pelo APP Shell Box utilizando o cartão de crédito cadastrado e no webPosto PDV é feita a validação pela opção ShellBox e o Pagamento entrará conforme a imagem abaixo.

### Como funciona «Pagamento integral em Dinheiro» em «Shell Box (Loja)»?

O pagamento é feito por meio do webPostoPDV e o cliente irá utilizar o APP Shell Box para pontuar.

### Como funciona «Pagamento parcial» em «Shell Box (Loja)»?

A venda terá dois lançamentos, um Shell Box e outro em outra forma de Recebimento.
Caso aconteça alguma falha o sistema irá mostrar o aviso abaixo, basta clicar em Cancela - Escpara repetir o processo de recebimento, e selecionar novamente a opção Shell - S.

### Como funciona a integração «Shell Box (Pista)» com o webPosto?

O Shell Box é uma aplicação onde o cliente paga sem contato, participa automaticamente das promoções vigentes e tem benefícios.
Mais informações em:
https://www.shell.com.br/motoristas/promocoes-e-campanhas/app-shell-box.html
Este manual tem como objetivo mostrar as Configurações necessárias no webPosto e o funcionamento da Integração com o app Shell Box no webPostoPDV Pista.
Esta integração não necessita de liberação do Comercial ou Suporte da Quality.

### Como funciona «Instalação do serviço (ShellBox Pista)» em «Shell Box (Pista)»?

Faça o download do atualizador mais recente presente no FTP através do link a seguir:
http://arquivo.qualityautomacao.com.br/PDV/Versoes/webPostoPDV/
Marque apenas o serviço Serviço ShellBox e efetue a instalação.
Será criado um ícone de configuração na área de trabalho acesse-o para realizar a instalação e configuração do serviço.
Ao clicar pela primeira vez será necessário apontar o IP, Porta e Nome do Banco na Configuração do Banco de Dados.
Clique em Instalar Serviço e após em Iniciar Serviço.
Atenção! O recebimento das informações está condicionado a liberação pelo próprio Shell Box, sendo necessário abrir um chamado na Shell: https://www.conexaoshell.com.br/login

### Como funciona «Cadastro de Administradoras (ShellBox Pista)» em «Shell Box (Pista)»?

Para que as informações do pagamento sejam identificadas e a integração ocorra em sua plenitude, é necessário que no cadastro das administradoras sejam inseridas as nomenclaturas para definir em qual será lançada os respectivos valores.
O campo a ser preenchido é “Administradora PDV Móvel”, disponibilizado ao habilitar a flag “Usa PDV Movel”.
E no campo “Tipo Administradora”, precisa estar selecionado como “Carteira Digital.
Nas versões do PDV 24.02 ou superiores, as administradoras que estiverem com a flag marcada de “Imprime Comprovante” será exibida a tela ao finalizar a venda se o usuário quer ou não imprimir o comprovante padrão do webPosto.
Localização: Retaguarda > Cadastros > Administradoras > Dados

### Como funciona «Nomenclaturas das Administradoras para versão do serviço 24.09.5.1 ou superior: (ShellBox Pista)» em «Shell Box (Pista)»?

Devido a alteração da rotina da integração, o cadastro da nomenclatura na administradora, no campo “Administradora PDV Móvel”, deverá ser de acordo com os métodos disponíveis no Shell Box.
Como a quantidade é expressiva, existe a opção de incluir na mesma administradora, separando as nomenclaturas por ponto e vírgula, diversos tipos, conforme exemplo:
1. SHELLBOX DESCONTO: SHELLBOX DESCONTO RAIZEN;SHELLBOX SHELL BOX CLUBE;SHELLBOX DINHEIRO
2. SHELLBOX CREDITO: SHELLBOX CARTAO DE CREDITO;SHELLBOX NUPAY CREDITO;SHELLBOX PARCEIRO DE ABASTECIMENTO;SHELLBOX EMPRESAS;SHELLBOX CARTEIRA DIGITAL;SHELLBOX CREDITO COMBUSTIVEL;SHELLBOX PAYPAL
3. SHELLBOX PIX: SHELLBOX PIX
4. SHELLBOX DEBITO: SHELLBOX CARTAO DE DEBITO;SHELLBOX NUPAY DEBITO
Somente o desconto concedido pelo Shell Box que é necessário mapear na administradora.
O desconto configurado pelo posto no portal do Shell Box como por exemplo: SHELLBOX MINHAS CAMPANHAS, é aplicado diretamente como desconto no abastecimento.
- SHELLBOX CARTAO DE CREDITO
- SHELLBOX CARTEIRA DIGITAL
- SHELLBOX CREDITO COMBUSTIVEL
- SHELLBOX CARTAO DE DEBITO
- SHELLBOX DESCONTO RAIZEN
- SHELLBOX DINHEIRO
- SHELLBOX EMPRESAS
- SHELLBOX NUPAY CREDITO
- SHELLBOX NUPAY DEBITO
- SHELLBOX PARCEIRO DE ABASTECIMENTO
- SHELLBOX PAYPAL
- SHELLBOX PIX
- SHELLBOX SHELL BOX CLUBE
Para realizar a atualização do serviço é necessário:
1. Parar o serviço webPostoShellBoxIntegracao em execução e realizar uma cópia de backup do executável na própria pasta C:\Quality\Services\webPostoShellBoxIntegracao;
2. Ajustar o cadastro das administradoras, alterando as nomenclaturas já existentes dos itens 1 e 2, e cadastrando a nova “SHELLBOX DEBITO” do item 4 (É necessário realizar na versão do retaguarda 24.9 ou superior);
3. Aguardar a atualização na base local;
4. Atualizar utilizando o último arquivo do FTP e iniciar o serviço;
5. Acompanhar as novas transações para verificar se houve o cadastro incorreto das nomenclaturas.

### Como funciona «Cadastro de PDV (ShellBox Pista)» em «Shell Box (Pista)»?

Localização: Retaguarda > Cadastros > PDV > Cadastro > Configuração
Não é possível bloquear a forma de pagamento selecionada pelo cliente no app, no entanto, é possível bloquear o prazo, impedindo dar a baixa do abastecimento com a finalização da venda.
Necessita configurar a chave do PDV:
“PDV-Tipo prazo abastecimento pré-pago permitido”
Poderá utilizar no campo “Valor” as nomenclaturas: “DINHEIRO” ou “CARTÃO.
Ou, no webPostoPay, a partir da versão 25.7.5.1 ou superior do app e serviço, configurar para que os valores pagos em DINHEIRO não finalize a venda automaticamente, permitindo realizar o lançamento de outra forma de pagamento, sendo a chave “PAY-Lança pagamento em dinheiro pré-pago automático” devendo estar configurada no campo “Valor” com a nomenclatura “Não”.

### Como funciona «Fluxo de Atendimento no webPostoPDV (ShellBox Pista)» em «Shell Box (Pista)»?

Quando um abastecimento for pago utilizando o ShellBox, irão aparecer na coluna Pré Pago com as classificações SHELLBOX CREDITO e SHELLBOX DINHEIRO.
Ao Fechar a Venda, o abastecimento Pré Pago SHELBOX CREDITO será lançado automaticamente o pagamento no prazo CARTÃO conforme abaixo.
Ao Fechar a Venda, o abastecimento Pré Pago SHELBOX DINHEIRO será lançado automaticamente o pagamento no prazo DINHEIRO conforme abaixo.

### Como funciona «Consulta proativa no webPostoPDV (ShellBox Pista)» em «Shell Box (Pista)»?

Disponível na versão 25.07.5.1 ou superior do webPostoPDV.
Caso algum abastecimento não realize a vinculação automática com a transação, é possível realizar uma consulta proativa no webPostoPDV com o ID Transação impresso no comprovante do Shell Box.
A função está localizada na área de consultas, na opção “Shell Box Pista”.
webposto - consulta proativa transação shell box pista.mp4

### Como funciona «Fluxo de Atendimento no webPostoPay (ShellBox Pista)» em «Shell Box (Pista)»?

Quando um abastecimento for pago utilizando o ShellBox, irá surgir um ícone com a informação que já consta pago, precisando apenas selecionar para finalizar a venda.
pay - shellbox pista - credito + desconto + minha campanhas.mp4

### Como funciona a integração «Integração com o Baratão Combustíveis» com o webPosto?

https://barataocombustiveis.com.br/
A integração com o aplicativo do Baratão Combustíveis facilita a comunicação das informações de vendas realizadas para os clientes que utilizam o aplicativo.
Atenção!
1 - É necessário utilizar um IP Fixo onde for instalado o serviço SIGAFServer e informar no contato do suporte Baratão Combustíveis:
+55 61 998845257
2 - O usuário do windows deve ser Administrador e ter senha, pois será necessário para configuração do serviço.
3 - A equipe do Baratão instalará o app Baratão Frentista em um celular do posto. Não tem como instalar em POS (será usado um link privado da baratão. Este app não está disponível na App Store).

### Como funciona «Cadastro de Administradora» em «Integração com o Baratão Combustíveis»?

Cadastre a opção BARATÃO como Administradora, configure “Usa PDV Móvel”, escolha uma gestora e insira "BARATAO" no campo Administradora PDV Móvel.

### Como funciona «Instalação do Serviço SIGAFServer» em «Integração com o Baratão Combustíveis»?

No SetupPDVServiços marque a opção Serviço SIGAFServer e clique em Avançar.
Depois de instalar o serviço, vamos fazer a configuração de Logon, indo em Serviços, acessando as Propriedades do webPostoSIGAFService, na guia: Logon. Seleciona o Usuário do Windows (que deve ser Administrador) e a senha utilizada para acessar o computador, caso não tenha senha, só criar uma.
explorer_7B6w7aGr07.mp4
explorer_exrUAyVNSG.mp4
Em seguida, vamos criar as portas de Entrada e Saída “7080” do Baratão. Dentro do Windows Defender Firewall, em Configurações Avançadas, Crie uma Porta de Entrada e um Porta de saída 7080, com nome Baratao.

### Como configurar «Integração com o Baratão Combustíveis»?

Nas configurações do Serviço de Automação. ao configurar o concentrador deverá ser configurado a porta auxiliar da automação que será utilizada para comunicar com a automação, são normalmente utilizadas a 857 ou a 1771 e marca a flag “ Dupla Identificação “, como mostrado no print abaixo:
Por fim, ressaltamos que o IP do computador onde o serviço está rodando deve estar como IP fixo, para uma conexão estável. No Aplicativo Baratão Frentista, o IP deve ficar dessa forma: “HTTP://[IP-DA-MAQUINA-DO-SERVIÇO]:[PORTA-CONFIGURADA-DENTRO-DO-WINDOWS-DEFENDER-FIREWALL ]”. Exemplo: HTTP://192.168.1.210:7080

### Como funciona a integração «Sem Parar» com o webPosto?

Com o Sem Parar instalado, o cliente tem a facilidade de abastecer e efetuar o pagamento sem sair do veículo. Ao chegar a um posto de combustível, o motorista identifica o local, estaciona junto à bomba e indica que deseja abastecer com CTF. Em seguida, o frentista conecta o bico ao tanque do veículo, e o sistema CTF realiza a autenticação online do veículo para liberar o combustível.

### Como funciona «Instalação do serviço» em «Sem Parar»?

Para instalar o serviço, Crie uma pasta no diretório C:\Quality\Services com nome de [webPostoSemPararIntegracao].
Criado a pasta faça download do atualizador mais recente presente no FTP através do link a seguir:
http://arquivo.qualityautomacao.com.br/PDV/Versoes/webPostoPDV/
Marque apenas o serviço SemParar e efetue a instalação.
Será criado um ícone de configuração na área de trabalho acesse-o para realizar a instalação e configuração do serviço

### Como configurar «Sem Parar»?

Para configurar a baixa de combustível automático pelo Sem Parar é necessário cadastrar uma administradora com o campo Administradora PDV Móvel com o texto “SEM_PARAR”.
Preencha o código da integração fornecido pelo equipamento do Sem Parar, em Administração > Integrações > Token Integração > Sem Parar.
Em cadastro de Bico, informe o IP do equipamento Sem Parar.
Quando um abastecimento for pago utilizando o Sem Parar, vai aparecer nesse coluna pré-pago classificado como SEM_PARAR.
Quando entrar para pagar, já vai ser lançado automaticamente o pagamento do SEM PARAR.

### Como funciona a integração «Validar comunicação SemParar» com o webPosto?

Este tópico auxilia na validação de comunicação do SemParar quando obtendo erros de comunicação no serviço, possibilitando uma validação se o aparelho disponibilizado para o cliente está operacional e se está respondendo adequadamente as requisições. Para isto, utilizaremos a ferramenta Insomnia, que possibilita realizar requisições ao aparelho por fora do serviço.
Como utilizar Insomnia para validar comunicação com SemParar:
Baixe o arquivo que será necessário para realizar a importação e consulta.
1 - Após instalar, clique em “Continue”
2 - Clique em “Use local Scratch Pad”
3 - Clique em “Scratch Pad” no canto superior esquerdo, e depois em “Import”
4 - Na nova tela aberta, clicar em “Choose Files”, e selecione o arquivo “curl.txt” disponibilizado no início do tópico
5 - Após selecionado, clique em “Scan”, que habilitará a opção para “Import”
6 - Após importado, será possível clicar na consulta na lista a esquerda, possibilitando alterar o IP de que deve ser utilizado na parte com a opção “POST”. Altere para o IP do bico que está sendo utilizado na requisição.
7 - Para realizar a consulta, navegue para a aba “Body”, e altere o texto com a requisição sendo enviada no log do serviço SemParar. Após a alteração, clique em “Send”
Exemplo de teste no log a ser coletado:
Exemplo utilizando no Insomnia:

### Como funciona a integração «CRM ROCK com webPostoPDV Fidelidade» com o webPosto?

Esta página visa orientar sobre a configuração e o funcionamento do programa de fidelidade CRM ROCK. Não há necessidade de liberação comercial.
Atenção! 1 - Pegar com a CRM ROCK as URLs, Usuário e Senha, pois em cada cliente a CRM ROCK montará um ambiente, com isso, cada cliente terá uma URL própria.
2 - Atualizar o webPostoPDV para a versão 25.6 ou acima.

### Como funciona «Vincular URLs, usuário e senha em Integrações» em «CRM ROCK com webPostoPDV Fidelidade»?

Em Administração > Integrações, acesse a aba de Fidelidades Integrações, e clique em “+“ para adicionar a linha com as URLS da fidelidade CRM ROCK.
Em Fidelidade seleciona a opção “CLUBE_FIDELIDADE_CRM“ e informa as URLs, usuário e senha fornecidos pela CRM ROCK.
URL Voucher
URL Finalizar Venda
URL Cancelamento
URL Gerar token
Usuário
Senha

### Como funciona «Funcionamento no webPostoPDV» em «CRM ROCK com webPostoPDV Fidelidade»?

No momento da finalização da venda no PDV, o cliente deverá informar o código do voucher para registrar o desconto correspondente no abastecimento. Em seguida, deverá selecionar a forma de pagamento para quitar o valor restante após a aplicação do desconto.
explorer_bxdcY1h933.mp4

### Como funciona a integração «SouTag» com o webPosto?

A Soutag é um aplicativo que faz modificações de preços diretamente na Bomba. Esse acionamento é realizado quando o motorista, através do aplicativo da Soutag, seleciona o posto, bomba, tipo de combustível e forma de pagamento. Quando o motorista chega no posto, se direciona para a bomba configurada no aplicativo e o frentista faz o abastecimento até o limite programado no apk pelo usuário. A bomba não permitirá que saia mais combustível do que foi selecionado no aplicativo.
Essa integração é válida somente para motoristas profissionais (Motorista de App; Taxista; Entregador (carro); Autoescola; InterMunicipal; moto)

### Como configurar «SouTag»?

Para realizar o pagamento com a soutag é necessário cadastrar uma administradora como soutag, deverá marcar a opção “ Usa PDV Móvel” e no campo “ Administradora PDV Móvel ” digitar SOUTAG como mostra na imagem.

### Como configurar «SouTag» (Configuração no PDV)?

Para funcionamento da fidelidade, é necessário que os serviços do pay e PDV estejam atualizados nas versões 25.10 em diante, e o serviço Soutag, sejam instalados.
É necessário realizar a configuração junto com a automação para o funcionamento da mesma.
Após baixar o serviço, é necessário realizar a instalação do mesmo.
Após realizar a instalação é necessário iniciar o serviço. Ao iniciar o serviço, ele ficará lendo todos os registros da automação identificando quais registros foram feitos com o soutag.

### Como funciona a integração «Trocopay (Rodobank)» com o webPosto?

O Troco Pay é uma solução de gestão de troco digital integrada ao webPosto e à API Rodobank. Quando a venda é finalizada no PDV com a opção “troco em transferência”, o sistema captura automaticamente o valor do troco e, no fechamento do caixa, gera a despesa correspondente.
Esse valor é então enviado para a conta configurada e a API realiza o pagamento via Pix diretamente para a conta do usuário final (cliente do posto), disponibilizando o valor no aplicativo dele de forma automática, rápida e segura.
Não é necessário liberação de contrato comercial.

### Como configurar «Trocopay (Rodobank)»?

Integrado com o webPostoPDV, não funciona no webPostoPay.
PDV - Rodobank - Usuário PDV - Rodobank - Chave de autorização (Geralmente um hash separado por “-”) PDV - Usuário para cancelamento (Geralmente um email) PDV - Senha para cancelamento PDV - RODOBANK - Conta (Utilizar a referência do cadastro de Conta)
A chave “PDV-Permite troco em forma de Pagamento Transferência Bancária” como o Valor = SIM, para habilitar a opção de Troco em Transferência no final da venda.

### Como funciona «Fluxo de funcionamento no webPostoPDV» em «Trocopay (Rodobank)»?

No final da venda, ao selecionar a opção “Troco em Transferência” será exibida a opção “Trocopay”.


## WP PDV

### O que é «Atualizador do WP PDV e Serviços» e como funciona?

Antes de atualizar, verifiquem se a estrutura de serviços instalados estão conforme descrito abaixo.
Todos os serviços deverão ficar na pasta C:\Quality\Services, apenas o integra ficará na pasta C:\Quality\Web.
Os serviços utilizados devem estar em C:\Quality\Servicesconforme a imagem abaixo. Caso tenha algum serviço na pasta web(exceto o IntegraWebService que deve permanecer na pasta web) mover para a pasta Services (para isso pare os serviços, desinstale e instale na pasta Services). O Serviço webPostoFiscalServerficará dentro da pasta webPostoPayServer.

### Como funciona «Realizar o backup do banco» em «Atualizador do WP PDV e Serviços»?

Por segurança é aconselhável realizar um backup do banco antes de realizar o procedimento de atualização via setup. Abaixo segue o procedimento para realizar o backup no PgAdmin III. Selecione o banco de dados, após clique em Backup…,preencha as informações conforme o exemplo abaixo e clique em Backup.
Aguarde o Backup ser realizado.
Após a finalização do processo clique em Done.

### Como funciona «Parar todos os serviços em execução» em «Atualizador do WP PDV e Serviços»?

Em Serviços no Windows, encontre todos os serviços do webPosto em execução e clique em Parar.

### Como funciona «Executar o Setup PDV e Serviços» em «Atualizador do WP PDV e Serviços»?

Faça o download do setup arquivo.qualityautomacao.com.br/PDV/Versoes/webPostoPDV/ e execute o arquivo. Depois certifique-se de selecionar o webPostoPDV e todos os serviços que o cliente utiliza, e clique em Avançar.
ATENÇÃO!
- O serviço PulserWeb não estará neste pacote de instalação pois não se conecta ao banco local;
- Como padrão do Setuptodos os serviços já vem marcados, para agilizar o processo de atualização deixe marcado apenas os serviços que a Filial utiliza.
Aparecerá a lista com todos os itens a serem instalados/atualizados.
Nesta tela o processo está finalizado, basta clicar em Concluir.

### Como funciona «Finalizando o processo» em «Atualizador do WP PDV e Serviços»?

Após realizar todo o processo acima, reinicie todos os serviços no Windows e verifique se todos os componentes desta filial estão funcionamento normalmente (webPostoPDV, e os serviços).

### O que é «Configurações WP PDV» e como funciona?

Para imprimir um Relatório de Movimentação, precisa ir em:
webPostoPDV > Fechamento de Caixa > Movimentação > Imprimir
Para imprimir o relatório de movimentação de caixa no PDV utilize o atalho [F7] para acessar o fechamento de caixa, clique no botão movimentação, o sistema exibira uma tela com as informações de movimentação, então clique na impressora no canto superior direito da tela de movimentações.

### Como funciona «Relatório de vendas por grupo» em «Configurações WP PDV»?

Para que o relatório de vendas por grupo seja exibido nos relatórios de movimentação no PDV, as seguintes chaves precisam ser configuradas nas configurações do PDV:
PDV-Mostra valores do caixa no Fechamento do Turno(SIM) PDV-Imprime Resumo Vendas Grupos Final Turno(SIM) PDV-Relatório vendas por produto(SIM) PDV-Bloqueia Consultas totais Operador Ctrl + T (NÃO)

### Como funciona «“Detalhes de valores em dinheiro”, o que representa» em «Configurações WP PDV»?

Os detalhes de valores em dinheiro no relatório é um resumo de todos os valores lançados no caixa, independente se foi em dinheiro, cartão, PIX e que NÃO são originados de vendas, ou seja, é só um detalhamento das transações lançadas no caixa, como fundo de caixa, suprimentos, serviços que não são decorrentes de vendas.

### Como funciona «Nota Fiscal Não Processada» em «Configurações WP PDV»?

- O que fazer quando aparece a informação no Pdv falando que existe nota fiscal não processada. Favor corrigir nota?
Precisa ir no [Ctrl] + [F] no PDV e verificar em pendentes ou não processada, e reenviar a nota.

### Como funciona «Abastecimento manual» em «Configurações WP PDV»?

Para inserir um abastecimento manual utilize o atalho [Ctrl] + [I], escolha o bico, digite a litragem ou valor do abastecimento e Confirma [F10].

### Como funciona «Abertura de turno e de Caixa» em «Configurações WP PDV»?

Utilize o atalho [Alt] + [F7] para abertura de caixa e [Ctrl] + [Alt] + [F7] para abertura de turno.

### Como funciona «Alteração de Senha de Funcionário» em «Configurações WP PDV»?

Para alterar a senha de funcionário no PDV utilize o atalho [F6], em seguida clique em “Alterar Senha”, digite a senha atual, digite a nova nos campos “Nova senha” e “Confirme a nova senha”, sem seguida utilize o atalho [F10] ou clique em “Confirma”

### Como funciona «Solicitação de Alteração de Operação» em «Configurações WP PDV»?

Para solicitar aprovação para executar um processo ou função que o usuário não tenha permissão, basta clicar no botão “Solicitar aprovação” na tela que exibe que o usuário não tem permissão.


## WP PDV > Configurações WP PDV

### O que é «Manutenção de Configurações do WP PDV» e como funciona?

A seção de Manutenção de configurações do PDV no Cadastro de PDV possibilita que usuários com Login de Suporte copiem chaves de configuração do PDV em massa para diversos PDVs.
Atenção!
A utilização desta tela é exclusiva da equipe de Suporte webPosto.
Cadastros > PDV> Configurações
Basta selecionar um PDV de Origem.
Selecionar a(s) chave(s) e o(s) PDV(s) de Destino para replicar as chaves selecionadas.
Após conferir os valores das chaves e selecionar os PDVs desejados, basta salvar.
Ao utilizar esta funcionalidade, é crucial exercer extrema cautela, uma vez que qualquer alteração incorreta em massa pode afetar significativamente a operação da pista e da conveniência.

### Qual é o passo a passo de «Manutenção de Configurações do WP PDV»?

É comum que um cliente solicite alterações em todos os PDVs ou PAYS da rede, como a geração de relatórios ou a ativação de novas funções. Abaixo, apresentamos uma configuração referente ao número máximo de parcelas no cartão de crédito que será aplicado em vários PDVs.

### O que é «Inserir logo marca na DANFe gráfica do cupom» e como funciona?

Sem a opção de DANFE gráfica não gera a logo.
Para inserir a logo marca no cupom com a opção de Danfe gráfico é necessario alterar a chave de PDV: NFCE-Danfe grafico SIM.
Após alterar a chave de PDV é necessário inserir/trocar o arquivo da pasta C:\Quality\NFCe para a logo desejada.
Cupom com a DANFE ativa:
Cupom sem a DANFE:


## WP PDV

### O que é «Cancelamento de Cupom» e como funciona?

Para Cancelar o cupom Fiscal. precisa ir em:
webPostoPDV > NFCe/SAT > Selecione > Cancelar NFCe
O cancelamento de um cupom fiscal deve ser realizado dentro de 30 minutos após a sua emissão. Para efetuar o cancelamento, siga os passos abaixo:
1. Acesse os cupons pressionando o atalho [CTRL] + [E].
2. Selecione a opção “Autorizadas” [F1].
3. Escolha o cupom que deseja cancelar.
4. Clique em “Cancelar NFCe”.
5. Será solicitado que informe o motivo do cancelamento na tela seguinte.

### O que é «Soluções de Erros e Procedimentos relacionados ao WP PDV e WP PAY» e como funciona?

- Como modificar o número de conexões do Postgres
- Como resolver o erro de construção do XML
- Como instalar o PostgreSQL caso apareça o erro "Failed to load SQL modules into database cluster"
- Erro ao iniciar operadora, Verifique a configuração do WP PDV
- Função Bloquear Leitura da Automação


## WP PDV > Soluções de Erros e Procedimentos relacionados ao WP PDV e WP PAY

### Como modificar o número de conexões do Postgres?

Aumente o max_connections e shared_buffers no arquivo postgressql.conf em:
C:\Program Files\PostgreSQL\9.5\data\postgresql.conf [max_connections] = 100 >[max_connections] = 300 [shared_buffers] = 32MB >[shared_buffers] = 80MB
A configuração de parâmetro de shared_buffers determina quanta memória é dedicada ao PostgreSQLpara ser utilizada para o cacheamento de dados.
Se você possui um sistema com 1GB de RAM, um bom valor é 1/4 desta memória. Não é normal que você utilize mais que 40% do total da memória alocada para o PostgreSQL, portanto 25% é um tamanho ideal.
Se o seu sistema for 32-bit, não é prático configurar valores acima de 2.5GB de RAM. Em sistemas Windows, valores altos configurados no shared_buffers não são tão efetivos, portanto, mantenha valores baixos (512M max).
Modifique kernel.shmmax
Você precisa modificar o kernel.shmmax um pouco maior do que foi configurado no shared_buffers: Em /etc/sysctl.conf configure o parâmetro como abaixo. Isto irá (A seguinte configuração irá aumentar para 96Mb) [kernel.shmmax]=100663296

### Como resolver o erro de construção do XML?

Caso ocorrer irá aparecer a mensagem “Element '{http://www.portalfiscal.inf.br/nfe%7DinfRespTec' is unexpected” conforme destacado no log do PDV abaixo.
Este problema ocorre pois a chave PDV-Atualização automática do sistema está marcada com o valor NÃO, ao marcar como SIM, será utilizada a versão atualizada da Schemas para comunicação com a Sefaz, com novas tags anteriormente não utilizadas.
Portando, manter a chave PDV-Atualização automática do sistema com o Valor SIM.

### Como instalar o PostgreSQL caso apareça o erro "Failed to load SQL modules into database cluster"?

Caso na instalação do PostgreSQL apareça o erro abaixo siga o guia na sequência para prosseguir a instalação.
1. Abra o Prompt de Comando como Administrador
2. Execute o comando
net user /add webposto 123456
3. Execute o comando (Se o Windows está em português, você deve digitá-lo usando “administradores”, caso esteja em inglês deverá ser digitado “administrators”)
net localgroup administradores webposto /add
4. Execute o comando abaixo
runas /user:webposto cmd.exe
Irá abrir outra tela executando com o usuário criado após isso selecione o caminho de onde está o instalador e execute a instalação conforme abaixo:
5. Após este procedimento e conseguir realizar a instalação normalmente, execute o comando abaixo:
net user /delete webposto

### Como resolver «Erro ao iniciar operadora, Verifique a configuração do WP PDV»?

Este procedimento deve ser realizado pelo suporte ao sistema webPosto.
Ao acessar o webPostoPay e aparecer a mensagem “Erro ao iniciar operadora Verifique a configuração do PDV”.
No Retaguarda, no Cadastro de PDV, nas chaves de configuração, preencha a chave “TEF-Tipo de Gerenciador TEF“ com a operadora da maquininha smart do cliente.

### O que é «Função Bloquear Leitura da Automação» e como funciona?

A função Bloquear Leitura da Automação foi desenvolvida para atender uma necessidade operacional muito comum em postos de combustível: a troca de turno entre equipes de frentistas. Ela garante que os abastecimentos realizados durante o intervalo entre o fechamento de um turno e a abertura do próximo sejam corretamente atribuídos à equipe responsável, sem gerar inconsistências financeiras ou operacionais no caixa.

### Por que essa função existe?

Em postos de combustível, os abastecimentos são capturados continuamente pela automação e vinculados ao turno que estiver aberto no momento. Sem um mecanismo de bloqueio, qualquer abastecimento realizado enquanto a equipe antiga ainda está fechando o caixa seria indevidamente atribuído ao turno anterior, mesmo que o frentista responsável já pertença à nova equipe. Isso gera divergências no fechamento, retrabalho e possíveis prejuízos para os funcionários.
O bloqueio resolve esse problema ao pausar temporariamente a leitura dos abastecimentos pela automação, mantendo-os em memória até que o momento certo de vinculá-los chegue.

### Como funciona «Encerramento do turno atual» em «Função Bloquear Leitura da Automação»?

Quando a equipe do turno que está saindo inicia o processo de fechamento de caixa, um funcionário autorizado aciona o bloqueio através do atalho de teclado Ctrl + B. A partir desse momento, todos os abastecimentos que forem realizados nas bombas ficam retidos na memória da automação e não são lidos nem vinculados a nenhum turno.
Isso permite que o caixa do turno anterior seja fechado com exatidão, sem o risco de novos abastecimentos "contaminarem" os valores do fechamento.

### Como funciona «Período de bloqueio ativo» em «Função Bloquear Leitura da Automação»?

Durante o bloqueio, as bombas continuam operando normalmente — os frentistas da nova equipe podem abastecer veículos sem interrupção. Os abastecimentos são registrados normalmente pelos equipamentos, porém ficam em fila na memória da automação, aguardando liberação. Nenhum dado é perdido nesse processo.

### Como funciona «Abertura do novo turno e liberação» em «Função Bloquear Leitura da Automação»?

Assim que a nova equipe realiza a abertura do seu turno no sistema, um funcionário pressiona novamente o atalho Ctrl + B para desbloquear a leitura. Nesse momento, a automação processa todos os abastecimentos que estavam retidos em memória e os vincula corretamente ao turno recém-aberto, garantindo que cada abastecimento caia no período contábil correto.

### Como funciona «Resumo do fluxo operacional» em «Função Bloquear Leitura da Automação»?

Turno anterior fechando o caixa > Funcionário pressiona Ctrl + B > Leitura bloqueada > Abastecimentos da equipe do novo turno ficam retidos em memória > Nova equipe abre o turno > Funcionário pressiona Ctrl + B novamente > Leitura liberada > Abastecimentos são vinculados ao novo turno.

### Como funciona «Pontos de atenção» em «Função Bloquear Leitura da Automação»?

Responsabilidade pelo acionamento: É importante que apenas funcionários autorizados realizem o bloqueio e a liberação, evitando que o atalho seja acionado acidentalmente durante o expediente normal, o que poderia causar acúmulo indevido de abastecimentos em memória.
Tempo de bloqueio: O período entre o bloqueio e a liberação deve ser o mais curto possível — correspondendo apenas ao tempo necessário para o fechamento do caixa anterior e abertura do novo turno. Bloqueios prolongados podem acumular muitos registros em memória e dificultar a conferência posterior.
Abastecimentos em memória não são perdidos: Mesmo que o sistema seja reiniciado durante o bloqueio, os registros permanecem seguros, pois ficam armazenados na memória da automação até serem liberados.
Conferência após liberação: Após o desbloqueio, recomenda-se que a nova equipe confirme se todos os abastecimentos esperados foram corretamente importados para o seu turno antes de prosseguir com as operações.

### Quais são os benefícios de «Função Bloquear Leitura da Automação»?

Essa funcionalidade traz precisão no fechamento de caixa de cada turno, justiça na atribuição dos abastecimentos a cada equipe, continuidade operacional nas bombas sem necessidade de interromper atendimentos, e rastreabilidade completa dos registros, sem risco de perda de dados durante a transição.


## WP PDV

### O que é «Vendas e lançamentos financeiros no WP PDV» e como funciona?

Esta página visa orientar sobre algumas operações de venda e lançamentos financeiros no webPostoPDV.

### Como funciona «Lançamento de venda com desconto no item» em «Vendas e lançamentos financeiros no WP PDV»?

Para lançar uma venda com desconto no item no PDV utilize o atalho [F11] para adicionar produto a venda, selecione o produto, digite a quantidade, insira o valor do desconto em Reais ou Percentual, em seguida basta confirmar [F10].

### Como funciona «Inclusão de pré-pago para um cliente» em «Vendas e lançamentos financeiros no WP PDV»?

Para incluir pré-pago para um cliente utilize o atalho [Ctrl] + [G], selecione o cliente, informe o valor e a forma de recebimento, insira uma observação e confirme [F10]. Ao final do processo será impresso o comprovante.

### Como funciona «Lançamento de Empréstimo» em «Vendas e lançamentos financeiros no WP PDV»?

Para lançar um empréstimo no PDV, utilize o atalho [F8], pesquise e identifique o cliente, informa o valor, placa e nome do motorista, em seguida basta confirmar [F10]

### Como funciona «Inclusão de Financeiro de Serviço» em «Vendas e lançamentos financeiros no WP PDV»?

Para incluir um o registro financeiro de serviço no PDV utilize o atalho [Ctrl] + [O], digite o valor e sua forma de recebimento, escolha o serviço, digite uma observação em seguida “Confirma” [F10].

### Como funciona «Inclusão de cheque troco» em «Vendas e lançamentos financeiros no WP PDV»?

Para incluir um cheque troco no PDV utilize o atalho [Ctrl] + [Shift] + [T], selecione a conta, a data de “Bom Para”, o número do cheque, número de parcelas, digite o valor, selecione o Plano de Contas e o Centro de Custos, escreva uma observação e em seguida “Confirma” [F10].

### Como funciona «Lançamento de Vale de Funcionário» em «Vendas e lançamentos financeiros no WP PDV»?

Para registrar um vale para um funcionário utilize o atalho [Shift] + [Ctrl] + [F], selecione o funcionário, digite o valor e descrição, em seguida “Confirma” [F10].

### Como alterar PDV?

Para alterar o PDV utilize o atalho [Alt] + [F1], confirme que deseja trocar o PDV, informe o número do outro PDV, em seguida basta fazer login no outro PDV.

### O que é «Serviço de Baixa Automática de abastecimentos pendentes no WP PDV» e como funciona?

O serviço de baixa automática visa evitar que abastecimentos fiquem pendentes na tela. Ele emite automaticamente os cupons fiscais dos abastecimentos não finalizados, utilizando o método de pagamento em dinheiro e considerando o PDV, funcionário, série da NFC-e e cliente previamente configurados. Dessa forma, o sistema força a emissão dos cupons periodicamente, caso o frentista não finalize o processo corretamente — ou seja, não registre o financeiro vinculado ao abastecimento e não emita o cupom fiscal manualmente.
Atenção! O procedimento descrito a seguir deve ser realizado exclusivamente pelo Suporte do sistema webPosto. Para executá-lo, entre em contato com o seu canal de atendimento do suporte.
Após executar o SetupPDV Serviços, abra o atalho criado na Área de Trabalho e configure o código do PDV, do funcionário, se irá imprimir o cupom fiscal ou não, e o número de série para baixa da NFCe.
Caso o instalador não consiga configurar a Recuperação, configure manualmente em Serviços no windows.
Para o adequado funcionamento do serviço de baixa automática, é necessário que o LOGON esteja ativado com um usuário que possua privilégios de administrador (ADM). Ressalta-se que esse usuário deve ser diferente daquele utilizado para a execução do serviço, além de possuir o certificado digital instalado com a opção de exportação habilitada.

### Como configurar «Serviço de Baixa Automática de abastecimentos pendentes no WP PDV»?

Ative a chave “PDV-Utiliza serviço para baixa automática de abastecimentos“ com o valor igual a SIM, e para determinar os bicos para baixa automática utilize a chave “PDV-Bicos para baixa Automático(Branco todos)“, quando o valor estiver em branco permite todos os bicos, e para determinar somente um bico ou alguns digite os valores de referência dos bicos desejados.
Na chave “PDV-Cliente Baixa Abastecimento Automatica“ preencha o Valor com o código de referência do Consumidor final, é geralmente o “00001“, com até 5 dígitos.
Na chave “PDV-Tempo Abastecimentos Automático (MIN)“ preencha de quanto em quanto tempo (em minutos) será acionada a rotina de baixa automática de abastecimentos. Quando configurado como '0', não será acionada.

### Como funciona «Rotina da baixa automática em produção» em «Serviço de Baixa Automática de abastecimentos pendentes no WP PDV»?

Na baixa automática, o sistema considera o frentista como um dos critérios para o agrupamento dos abastecimentos na geração das vendas.
Explicando o cenário onde, por padrão, o PDV vai utilizar a seguinte chave ‘PDV-Quantidade abastecimento por Cupom’, que por padrão é preenchido com o valor '5', limitando até 5 abastecimento por cupom.
Como funciona o processamento?
Os abastecimentos são processados pela baixa automática em ordem decrescente de data e hora, ou seja, os abastecimentos mais recentes são processados primeiro, seguindo posteriormente para os mais antigos.
Durante esse processamento, o sistema verifica o frentista responsável por cada abastecimento. Quando ocorre uma alteração de frentista entre abastecimentos consecutivos, a venda que está sendo formada é encerrada e uma nova venda é iniciada (obedecendo a rotina de execução do serviço - 60 segundos).
Por exemplo:
- 1: Abastecimento: Abastecimento A; Frentista: João; Comportamento: Inicia a venda
- 2: Abastecimento: Abastecimento B; Frentista: João; Comportamento: Agrupado na mesma venda
- 3: Abastecimento: Abastecimento C; Frentista: João; Comportamento: Agrupado na mesma venda
- 4: Abastecimento: Abastecimento D; Frentista: Pedro; Comportamento: Encerra a venda de João e inicia uma nova
- 5: Abastecimento: Abastecimento E; Frentista: Pedro; Comportamento: Agrupado na venda de Pedro
Dessa forma, a quantidade de abastecimentos por cupom não depende exclusivamente do limite máximo configurado. Mesmo que o sistema esteja configurado para permitir, por exemplo, até 5 abastecimentos por cupom, uma mudança de frentista durante o processamento pode provocar o encerramento da venda antes que esse limite seja atingido.

### Quais são exemplos práticos de «Serviço de Baixa Automática de abastecimentos pendentes no WP PDV»?

Considerando um limite de 5 abastecimentos por cupom e os seguintes abastecimentos:
- Abastecimento 1 — João
- Abastecimento 2 — João
- Abastecimento 3 — Pedro
- Abastecimento 4 — Pedro
- Abastecimento 5 — João
O sistema não necessariamente gerará um único cupom com os 5 abastecimentos. Como há alteração do frentista durante o processamento, os abastecimentos serão separados conforme a lógica atual de agrupamento.

### Como funciona «Resumo» em «Serviço de Baixa Automática de abastecimentos pendentes no WP PDV»?

A baixa automática atualmente considera o frentista no agrupamento dos abastecimentos. Sempre que ocorre uma mudança de frentista durante o processamento, a venda em andamento é encerrada e uma nova venda é iniciada. Por isso, um cupom pode conter menos abastecimentos do que o limite máximo configurado.

### O que é «Cupom de Sorteio» e como funciona?

Abaixo temos descritas as chaves de configuração do Grupo “ CUPOM_SORTEIO ”.
Cupom Sorteio - Tipo (1-A cada, 2-A partir de, 3-A partir de/A cada): Esta chave define como será aplicada a regra de Valor (R$) para a impressão dos cupons de sorteio, podendo ser configurada de três maneiras: Opção 1: “A cada” (por exemplo, a cada 50 reais, um cupom é impresso); Opção 2: “A partir de” (por exemplo, a partir de 50 reais, apenas um cupom é impresso); Opção 3: “A partir de/A cada” (por exemplo, a partir de 200 reais, um cupom é impresso, e a cada 100 reais adicionais, mais um cupom é gerado). Cupom Sorteio - Valor (R$) de referência para emissão. A partir de: Esta chave determina a partir de qual valor de venda será emitido o cupom de sorteio, Cupom Sorteio - Valor (R$) de referência para emissão. A cada: quando selecionado a opção 2…
As chaves abaixo devem ser preenchidas com os valores “SIM” ou “NÃO” para determinar quais linhas serão exibidas no cupom de sorteio. Cupom Sorteio - Solicita Telefone Cupom Sorteio - Solicita Nome Cupom Sorteio - Solicita Endereço Cupom Sorteio - Solicita Email Cupom Sorteio - Solicita Cidade Cupom Sorteio - Solicita CPF Cupom Sorteio - Solicita CEP Cupom Sorteio - Solicita Bairro
As chaves abaixo se tratam das mensagens de Corpo, Cabeçalho e Rodapé. Cupom Sorteio - Mensagem de corpo Cupom Sorteio - Mensagem de cabeçalho Cupom Sorteio - Mensagem de rodapé
Abaixo temos a chave que limita a quantidade de cupons de sorteio. Cupom Sorteio - Limite Máximo de Cupons
A chave que define se a regra de aplicação do cupom de sorteio será por Produto ou apenas por Valor em reais é a opção "CUPOM_SORTEIO - Regra para impressão do cupom de sorteio por Produto". Quando configurada como NÃO, as regras serão aplicadas apenas com base no valor monetário (R$). Se marcada como SIM, a aplicação seguirá as diretrizes definidas na tela de Produto Sorteio no sistema de Retaguarda em Configurações > Produto Sorteio. Acesse a página abaixo para mais informações.

### O que é «webDisplay conectado ao WP PDV» e como funciona?

O webDisplay integra-se ao PDV Windows para oferecer ao consumidor final uma experiência de visualização completa, exibindo informações detalhadas do cliente e do carrinho de compras (produtos, preços, descontos e total), além de carrossel de promoções e sugestões de compras. O sistema permite pagamentos via QR code (PIX) ou carteira digital, avaliação do atendimento com notas de 1 a 5 e assinatura digital para notas promissórias, proporcionando praticidade e interatividade no processo de compra.
O webPostoPDV, Integraweb, e webPostoPayServer precisam estar atualizados para a versão 24.12 ou para a mais recente disponível no FTP. Além disso, o PDV Android também deve estar devidamente atualizado.
Existe também a opção do Configuração do webDisplay conectado ao PDV Android.

### Como configurar «webDisplay conectado ao WP PDV»?

No aplicativo PDV Android, é preciso acessar a opção “Alterar Configurações” para configurar o IP do local onde está instalado o serviço webPostoPayServer. Em seguida, é necessário selecionar o PDV desejado e ativar a opção "PDV Espelho". Veja também a parte: https://qualityautomacao.atlassian.net/wiki/spaces/webPosto/pages/edit-v2/643694596#Configura%C3%A7%C3%A3o-das-Imagens-do-Banner-e-Produtos-Sugeridos-(%E2%80%9CLeve-Tamb%C3%A9m%E2%80%9D).
2024-12-17 09-53-59.mkv

### Como funciona «Fluxo de assinatura de Nota Promissória» em «webDisplay conectado ao WP PDV»?

Ao realizar uma venda a prazo que exija a assinatura digital de uma promissória, será exibida uma tela para assinatura no WebDisplay. Fique atento às configurações apresentadas na página Promissória Digital no WP Pay.
As chaves de configuração deverão estar marcadas com o valor conforme abaixo: ”PDV - Utiliza mesa digitalizadora HUION” com o Valor = SIM ”PDV - Pad de Assinatura Habilitado” com o Valor = SIM
2024-12-18 10-39-00.mkv

### Como funciona «Pagamentos via QR code (PIX ou Carteiras Digitais)» em «webDisplay conectado ao WP PDV»?

Ao utilizar a rotina de recebimentos via PIX ou Carteiras digitais no webPostoPDV, será apresentado na tela do webDisplay o QR code para o cliente realizar o pagamento e após concluir o processo realizar a pesquisa de satisfação.
2024-12-17 09-45-19.mkv

### Como funciona «Pesquisa de satisfação» em «webDisplay conectado ao WP PDV»?

Ao final de cada venda será exibida no webDisplay uma pesquisa de satisfação.
2024-12-17 10-46-03.mkv

### Como funciona «Visualização das Notas de Avaliação» em «webDisplay conectado ao WP PDV»?

Na tela de Visualizar Vendas no menu Movimentos na coluna de “Avaliação“ contém as notas de cada venda.

### O que é «Assinatura Digital com Mesa Digitalizadora WACOM» e como funciona?

Chaves de configuração necessária para o PDV:
- PDV - Utiliza mesa digitalizadora HUION = SIM
- PDV-Pad de Assinatura Habilitado. = SIM

### Como configurar «Assinatura Digital com Mesa Digitalizadora WACOM»?

Após a instalação, execute o aplicativo Wacom Center instalado no computador e acesse a área de “ Configurações de mapeamento ”:
Sugerimos criar uma configuração própria para o QualityPDV_PAF clicando no símbolo de “mais” e selecionando o aplicativo “ QualityPDV_PAF “:
Na aba Caneta, execute um duplo clique na palavra “Clique” que fica abaixo da imagem da caneta e seleciona a opção “Cliques > Clique Duplo ”.
Também na aba Caneta, sugerimos também que seja utilizada a “Sensibilidade da Ponta” no segundo nível para que o Windows reconheça melhor a escrita da caneta.
Na aba Mapeamento, clique na opção de “Área da Tela” e altere de Inteira para “ Parte… ”, que abrirá automaticamente a próxima tela para que realizemos a configuração da área de escrita na tela.
Ao abrir a janela “Parte da Tela”, clique na opção “ Clique para Definir a Área da Tela ”, que irá alterar o cursor para selecionar a área de escrita no canto superior esquerdo e após o primeiro clique de seleção, irá mudar para o canto inferior direito:
A área para definir onde será reconhecido a cante pode variar dependendo do resultado esperado, mas sugerimos a seguinte configuração:

### Como solicitar a criação de usuário para acesso ao banco local?

Este procedimento descreve o processo para solicitar a criação de um usuário com acesso ao banco de dados local.

### Como funciona «Enviar e-mail com a solicitação» em «Como solicitar a criação de usuário para acesso ao banco local»?

Envie um e-mail para solicitacoes@webposto.com.br, incluindo no corpo da mensagem os seguintes dados: RAZÃO SOCIAL: CNPJ: NOME SOLICITANTE: CPF SOLICITANTE: E-MAIL DO SOLICITANTE: NOME USUÁRIO BANCO: [OPCIONAL]

### Como funciona «Assinatura do Termo de Responsabilidade» em «Como solicitar a criação de usuário para acesso ao banco local»?

Após o recebimento dos dados, será elaborado um Termo de Responsabilidade, que será enviado para o endereço de e-mail informado. O acesso será liberado somente após o retorno do termo devidamente assinado.

### Como funciona «Envio do usuário e senha para acesso» em «Como solicitar a criação de usuário para acesso ao banco local»?

Após a confirmação da assinatura, é necessário um prazo de até 3 dias úteis para que o usuário e a senha sejam enviados ao mesmo e-mail utilizado no envio dos dados.
Nota: O acesso será liberado exclusivamente para o CNPJ informado na solicitação.

### O que é «Mensagem "Este produto é do tipo USO CONSUMO não pode ser Vendido!"» e como funciona?

Caso ao realizar uma venda no webPostoPDV de um produto que não é de USO e CONSUMO e apareça a mensagem “Este produto é do tipo USO CONSUMO não pode ser Vendido!” conforme a imagem abaixo:
Marque a opção “ Controle de Estoque ” em Cadastros > Produtos > Selecione o Produto > aba Estoque.

### O que é «Atualizações e configurações necesárias para atender o Ajuste SINIEF 11/2025» e como funciona?

Esta página visa orientar sobre a configuração dos produtos webPosto para adequação ao Ajuste SINIEF 11/2025. Conforme estabelecido no referido ajuste:
Cláusula segunda O § 4º fica acrescido à cláusula primeira doAjuste SINIEF 11/2025com a seguinte redação:
“§ 4º Nas operações com mercadorias em que o destinatário precise ser identificado pelo Cadastro Nacional da Pessoa Jurídica - CNPJ, deverá ser utilizada a Nota Fiscal eletrônica - NF-e, modelo 55, prevista no Ajuste SINIEF nº 7, de 30 de setembro de 2005.”.
Cláusula terceira Este ajuste entra em vigor na data da sua publicação no Diário Oficial da União, produzindo efeitos a partir de 3 de novembro de 2025 em 05/01/2026 de acordo com o DESPACHO Nº 33, DE 8 DE OUTUBRO DE 2025. produzindo efeito em 04/05/2026 de acordo com o Ajuste SINIEF N° 43 publicado em 05/05/2025.
“ AJUSTE SINIEF Nº 30, DE 3 DE OUTUBRO DE 2025
Altera o Ajuste SINIEF nº 11, de 29 de abril de 2025, que altera o Ajuste SINIEF nº 19, de 9 de dezembro de 2016.
O Conselho Nacional de Política Fazendária - CONFAZ e a Secretaria Especial da Receita Federal do Brasil, na 198ª Reunião Ordinária do Conselho, realizada em Porto Alegre, RS, no dia 3 de outubro de 2025, tendo em vista o disposto no art. 199 do Código Tributário Nacional (Lei nº 5.172, de 25 de outubro de 1966), resolvem celebrar o seguinte
AJUSTE
Cláusula primeira A cláusula terceira do Ajuste SINIEF nº 11, de 29 de abril de 2025, publicado no Diário Oficial da União de 30 de abril de 2025, passa a vigorar com a seguinte redação:
"Cláusula terceira Este ajuste entra em vigor na data da sua publicação no Diário Oficial da União, produzindo efeitos a partir de 5 de janeiro de 2026.".

### Como funciona «Verificar versões que contém as tratativas» em «Atualizações e configurações necesárias para atender o Ajuste SINIEF 11/2025»?

Atualizar os produtos e serviços para no mínimo as versões abaixo:
webPostoPDV: 25.08.1 Integraweb: 25.08.1 webPostoPay: 25.9.1 webPostoPayServer: 25.9.1 webPostoFiscalServer: 25.9.1
Etapas:

### Como funciona «Pontos de atenção» em «Atualizações e configurações necesárias para atender o Ajuste SINIEF 11/2025»?

1. Regras Gerais
2. Sempre que o destinatário for pessoa jurídica (CNPJ), a emissão da NF-e (Modelo 55) será obrigatória.
3. Essa exigência se aplica também a atendimentos eventuais, como o abastecimento de veículos de clientes empresariais diretamente na pista. Nesses casos, não deverá ser emitido cupom fiscal (NFC-e) para posterior emissão de uma NF-e (modelo 55); a Nota Fiscal Eletrônica deve ser emitida imediatamente, no momento da venda.
4. Não é permitido registrar o cliente como “consumidor final” apenas para evitar a emissão da NF-e. Essa prática é considerada informação fiscal incorreta.
5. Empresas Atendidas Recorrentemente
6. Para clientes pessoa jurídica (CNPJ) que realizam abastecimentos frequentes, é necessário emitir NF-e para cada abastecimento.
7. Não é permitido substituir a emissão da NF-e pela NFC-e (Modelo 65) nesses casos.
8. Emissão para Pessoas Físicas
9. Para pessoas físicas (CPF/consumidor final), não há alterações.
10. A NFC-e (Modelo 65) continua sendo o documento fiscal adequado para essas operações.
11. Cartões Vinculados a Órgãos Públicos
12. Se o cliente for um órgão público ou possuir CNPJ vinculado ao cartão, a emissão deverá ser feita via NF-e (Modelo 55).
13. Resumo das Obrigações
14. CNPJ > Emissão obrigatória de NF-e (Modelo 55).
15. Pessoa Física (CPF) > Continua a emissão de NFC-e (Modelo 65).

### Como configurar «Atualizações e configurações necesárias para atender o Ajuste SINIEF 11/2025»?

Após atualização da versão do webPostoPDV, webPostoPay e Serviços, configurar a chave PDV-Permite emitir NFCe para CNPJ com o Valor igual a NÃO para todos os PDVs, PAYs e outros produtos que emitem NFCe (PDV Android).

### Como funciona «Funcionamento no webPostoPDV» em «Atualizações e configurações necesárias para atender o Ajuste SINIEF 11/2025»?

Quando o webPostoPDV estiver configurado, ao identificar um cliente pessoa jurídica (CNPJ), o sistema alterará automaticamente o tipo de documento fiscal para NF-e. Mesmo que o usuário tente retornar à emissão de NFC-e por meio de atalhos, o sistema forçará a emissão da NF-e, garantindo o cumprimento da obrigatoriedade fiscal.
Ao utilizar o fluxo via “F5 - Identificar cliente” a regra também será aplicada.

### Como funciona «Funcionamento no webPostoPay» em «Atualizações e configurações necesárias para atender o Ajuste SINIEF 11/2025»?

Ao finalizar a venda no webPostoPay identificando um cliente pessoa jurídica (CNPJ), o tipo de documento fiscal da venda será trocado automaticamente para NFE.
img-3391_fCIQXEfY.mp4

### Como funciona «Faturamento no Retaguarda» em «Atualizações e configurações necesárias para atender o Ajuste SINIEF 11/2025»?

A partir de 03/11/2025:
- A NFC-e (modelo 65) não poderá mais ser emitida para CNPJs;
- As operações destinadas à pessoa jurídica deverão ser feitas diretamente em NF-e (modelo 55);
- A rotina de importação de cupons para CNPJ, utilizada para geração de NF-e de simples faturamento, deixará de existir.
Em Financeiro > Títulos a Receber > Duplicatas o usuário poderá utilizar a opção de converter os títulos em Duplicata, e caso necessário a opção em Duplicatas de Mesclar > Unificar. Após realizar o Faturamento e enviar por e-mail o boleto e as informações selecionadas em Envio Simplificado, serão enviadas também todas as DANFES das NFEs emitidas em um documento PDF único.

### O que é «Micro Terminal (Wilbor)» e como funciona?

Esta página apresenta o passo a passo para a instalação e configuração do micro terminal Wilbor no PDV, com o objetivo de possibilitar a leitura e o reconhecimento dos produtos identificados por etiquetas de balança.

### Como funciona «Instalação do serviço» em «Micro Terminal (Wilbor)»?

Para a instalação do serviço é necessário entrar em https://arquivo.qualityautomacao.com.br/PDV/Versoes/webPostoPDV/25.10.5.1/SetupPDVServiços25-10-5-1.exe e realizar o download.
Após o download é necessário abrir os serviços e instalar “Serviço MicroTerminal”.

### Como configurar «Micro Terminal (Wilbor)»?

Após o download é necessário configurar as configurações do Micro Terminal (Verificar se as configurações padrões já funcionam e alterar somente o código do PDV).
Necessário clicar em gravar para salvar as configurações.

### O que é «Chaves de configuração do WP PDV associadas a Troco» e como funciona?

Segue abaixo a informação sobre a regra de troco no PDV referente às chaves indicadas:
A chave “ PDV-Permite Troco em Nota Promissória ” permite informar um valor maior do que o saldo a pagar do valor da promissória;
A chave “ PDV-Permite troco em forma de Pagamento Transferência Bancária ” habilita o botão de lançar o troco como transferência bancária no PDV.
A chave “ PDV-Valor Máximo de troco em Cartao ” valida o valor máximo de troco somente pelo tipo da forma de pagamento CARTÃO ou TEF.
A chave “ PDV-Valida NT2023.004 para máximo de troco ” bloqueia troco acima de R$ 300.000,00 caso esteja ativa.
A chave “ Permite troco em pré-pago ” é validada quando acionado o botão de troco em pré-pago;

### O que é «Controle de Estacionamento» e como funciona?

O controle de estacionamento no sistema webPosto tem como finalidade permitir que o cliente gerencie o estacionamento de seu posto, incluindo a possibilidade de realizar a cobrança pelo uso do espaço.
Disponível a partir da versão PDV-25.12, INTEGRA-25.12 e RET-25.10

### Como configurar «Controle de Estacionamento»?

Para habilitar o botão Controle de estacionamento é necessário colocar a permissão em Administração> Permissões.
Após a liberação vá em Configurações> Controle de Estacionamento. Em Controle de Estacionamento preencha o produto e o tempo que será cobrado.
Só podem ser cadastrados produtos do tipo serviço, pois tem impacto no lançamento de RPS no PDV.

### Como funciona «Chave PDV» em «Controle de Estacionamento»?

Em config pista habilitar a chave de PDV:
PDV - Utiliza Controle de Estacionamento: SIM

### Como funciona «Processo no PDV» em «Controle de Estacionamento»?

Para utilizar a função no PDV é necessário ir em Outros> Controle de Estacionamento.
Clique em incluir e preencha os dados do cliente e carro.
Para fazer o checkout selecione o carro e clique em finalizar. Preencha a data e hora e confirme.
Ao clicar em sim abrirá a tela para a finalização e emissão de RPS.

### Como fazer a instalação e Configuração do PDV: Passo a Passo Completo?

Este passo a passo contempla as instalações do WP PDV do novo instalador: “QualitySetup 2026.exe ".

### Como funciona «Instalação do TEF» em «Instalação e Configuração do PDV: Passo a Passo Completo»?

O primeiro passo do Setup é realizar download dos arquivos atualizados do TEF.
Esse arquivos estão no armazenados no FTP, e sempre que forem atualizados devem ser substituídos nessa pasta. https://arquivo.qualityautomacao.com.br/PDV/Extras/Setup/TEF/
1. Instalação do PDV – Servidor
Para instalar o PDV Servidor, selecione as três opções disponíveis na tela de instalação e clique em Avançar.
- Instalar Postgres (x64) - Marcando essa opção, o setup irá instalar o postgres 9.5, restaurar o backup do banco limpo, e inserir o insert de CNPJ e IDQ informado na janela aberta durante o processo.
- Instalar PDV - Aqui somente o executável e as pastas da quality serão criados. (Se for PDV Auxiliar marcar essa opção + o Atualizador).
- Atualizador - Nessa etapa o instalar executará o setup de atualização mais atual e estável disponível no FTP (Se for PDV Auxiliar marcar essa opção + Instalar PDV).
1. Preenchimento das Informações
Na etapa seguinte, será exibido uma tela com os campos que devem ser preenchidos com os dados do cliente:
- Porta do banco de dados: 5432 (Número apenas de exemplo, a porta varia a cada cliente)
- CNPJ do cliente: Inserir com a mascara de CNPJ, com pontos e hifen.
- IDQ do cliente: Inserir somente número.
Após preencher corretamente todas as informações, clique em Salvar.
1. Instalação do Banco de Dados
Na próxima tela, será solicitado o download do PostgreSQL 9.5. Selecione a opção Instalar e aguarde a conclusão do processo.
1. Continuação da Instalação do PDV
Após a finalização da instalação do Postgres e restauração do banco, clique em Avançar para prosseguir com a instalação do PDV.
6. Configuração de Conexão
Nesta etapa, informe os dados de conexão conforme o exemplo abaixo:
- Servidor: localhost (Se for o auxiliar, colocar o IP do servidor)

### O que é «Movimentações do Turno (Ctrl + F2) - Pesquisa geral nas abas» e como funciona?

Disponível a partir da versão: PDV-26.11.5.1 | Módulo: webPostoPDV > Movimentações do Turno (Ctrl + F2) | Referência: QP-37275 - Getting issue details... STATUS
Status da demanda: a QP-37275 está em Homologação. Revise esta página após a homologação final.

### O que é «Movimentações do Turno (Ctrl + F2) - Pesquisa geral nas abas»?

Objetivo: permitir que o operador localize rapidamente qualquer registro nas abas da tela Movimentações do Turno do webPostoPDV, digitando um termo em um campo de pesquisa geral acima do grid, sem precisar montar filtros pelo Filtro Avançado.
Quando utilizar: em postos de alto fluxo, quando o frentista ou operador precisa encontrar uma venda, cheque, cartão, nota, carta frete, sangria ou outro lançamento específico do turno — por exemplo, para conferir um cupom, um cliente, uma placa ou um valor.

### Quais são os benefícios de «Movimentações do Turno (Ctrl + F2) - Pesquisa geral nas abas»?

- Busca simples e rápida, sem conhecimento técnico sobre os filtros do grid.
- Pesquisa em todas as colunas da aba ao mesmo tempo.
- Disponível nas 18 abas com grid, com o mesmo comportamento em todas.
- Mesmo padrão de pesquisa já usado no Retaguarda (ex.: tela Ajuste de Estoque), reduzindo o tempo de treinamento.

### Quais são os pré-requisitos de «Movimentações do Turno (Ctrl + F2) - Pesquisa geral nas abas»?

- webPostoPDV na versão PDV-26.11.5.1 ou superior.
- Usuário com acesso à tela Movimentações do Turno no PDV.

### Como acessar «Movimentações do Turno (Ctrl + F2) - Pesquisa geral nas abas»?

Menu no sistema: webPostoPDV > Movimentações do Turno (atalho Ctrl + F2) > aba desejada > campo Digite para procurar…
Link de acesso: não se aplica (rotina do webPostoPDV).
Perfil necessário: o mesmo já exigido para abrir a tela Movimentações do Turno. Não foi criada permissão nova.

### Qual é o resumo rápido para usar «Movimentações do Turno (Ctrl + F2) - Pesquisa geral nas abas»?

Fluxo resumido:
[Ctrl + F2] > [Selecionar a aba] > [Digitar no campo de pesquisa] > [Conferir os registros filtrados]
- 1: Ação: No PDV, pressione Ctrl + F2.; Resultado esperado: Abre a tela Movimentações do Turno.
- 2: Ação: Selecione a aba desejada (ex.: Cartões).; Resultado esperado: O grid da aba é exibido com o campo de pesquisa acima dele.
- 3: Ação: Digite o termo no campo Digite para procurar….; Resultado esperado: O grid passa a exibir somente os registros que contêm o termo em qualquer coluna.

### Como funciona «Abrir a tela Movimentações do Turno» em «Movimentações do Turno (Ctrl + F2) - Pesquisa geral nas abas»?

1. No webPostoPDV, pressione Ctrl + F2.
2. Confira a data e o turno exibidos no topo da tela (use as setas << e >> para navegar entre turnos, se necessário).
3. Clique na aba que deseja consultar.

### Como funciona «Pesquisar nos registros da aba» em «Movimentações do Turno (Ctrl + F2) - Pesquisa geral nas abas»?

1. Clique no campo Digite para procurar…, localizado acima do grid.
2. Digite o termo da pesquisa: número do cupom, nome do cliente, placa, valor, nome do funcionário etc.
3. O sistema compara o texto digitado com todas as colunas do grid da aba e exibe somente os registros correspondentes.
4. Para voltar a ver todos os registros, apague o texto do campo de pesquisa.
Print da tela:

