# webPosto - WP Android - Perguntas e Respostas


## WP Android

### O que é «WP Android» e como funciona?

Baixe o aplicativo
- Configuração Conveniência (Mobile)
- Login Conveniência (PDV Android)
- Acessando e conhecendo Conveniência (PDV Android)
- Tela inicial Conveniência (Mobile)
- Categorias e produtos Conveniência (Mobile)
- Venda sem cliente identificado Conveniência (Mobile)
- Venda com cliente Identificado Conveniência (Mobile)
- Histórico de vendas Conveniência (Mobile)
- Operações Conveniência (Mobile)
- Configuração do webDisplay conectado ao PDV Android
- Banco de Produtos
- PDV Autoatendimento Android
- Imagens não carregam depois de configurado corretamente

### Como fazer a configuração Conveniência?

Deve ser cadastrado um PDV do Tipo Mobile, configurando os parâmetros de Centro de Custo e Estoque, separando os produtos que serão vendidos nesse PDV

### Como configurar «Configuração Conveniência»?

Antes de utilizar o Conveniência Mobile, é necessário realizar as Instalações do webPostoPayServer e o webPostoFiscalServer.
Instalação e Configuração Pay
Caso a conveniência utilize TEF como meio de pagamento, realize as configurações do TEF no link:Cadastro e Configuração (TEF)

### Como configurar «Configuração Conveniência» (Configuração de produtos/grupos)?

Para configurar as imagens a serem exibidas no webPostoConveniência, basta ir em Retaguarda>cadastro>Imagense inserir, a imagem em formato PNG.
As imagens são pesquisadas pela descrição na inserção de imagens.
O critério de posição do produto é configurado no retaguarda em cadastro de produtos>touch. Caso haja dois produtos com a mesma posição, o mais vendido virá primeiro, deve ser obrigatório o valor da posição touch maior que zero.
Acesse Retaguarda>Cadastro>Grupos e selecione a imagem em [imagem cadastrada]
Para o produto, acesse Retaguarda>Cadastro>Produtos>Touch e selecione a imagem desejada
não carregará as imagens no webPostoConveniência Mobile se não for configurado no banco local o IDempresa igual ao IDQ.
update empresa set idempresa =idq;
Terminando todo esse processo basta instalar o aplicativo pela Playstore.
Baixe o aplicativo
Ao atualizar uma imagem é necessário limpar o cache do dispositivo para que as imagens sejam baixadas novamente.
A limpeza de cache depende de cada dispositivo. Segue o exemplo em um dispositivo Android.

### O que é «Login Conveniência (PDV Android)» e como funciona?

Após feita as configurações, abra o app e selecione [Alterar Configurações], será solicitada uma senha que segue a seguinte lógica: (ANO) - (MÊS) - (DIA) - (HORA) = SENHA DE ACESSO
Ex.: [18/10/2022 16:11:20 (GMT-3)] >> (2022 - 18 - 10 - 16 - 3) = 1978
Insira o IP da máquina onde foi instalado os serviços Pay e Fiscal. Logo após selecione o PDV.1
Será usado o login do funcionário (WebpostoRetaguarda>Cadastro>Funcionários) para acessar o Conveniência.

### O que é «Acessando e conhecendo Conveniência (PDV Android)» e como funciona?

Na tela inicial é possível ver as categorias, a direita da tela é exibida a lista de produtos e o custo total.

### Como funciona «Produtos» em «Acessando e conhecendo Conveniência (PDV Android)»?

Dentro de uma categoria é possível visualizar os produtos pertencentes a categoria e adicioná-los à lista

### Como funciona «Identificar cliente» em «Acessando e conhecendo Conveniência (PDV Android)»?

Na tela principal nos ícones inferiores tem a opção de identificar cliente.

### Como funciona «Histórico de vendas» em «Acessando e conhecendo Conveniência (PDV Android)»?

No histórico de vendas (símbolo do relógio) contém a data, hora e valor de cada venda possibilitando o cancelamento da venda ou reimpressão.

### Como funciona «Operações» em «Acessando e conhecendo Conveniência (PDV Android)»?

Em operações (símbolo da engrenagem) é exibido o menu TEF, fechamento de caixa, fechamento de turno, sangria, suprimento e relatórios.

### O que é «Tela inicial Conveniência» e como funciona?

Na tela principal temos os seguintes itens:
1 - Busca de produtos
2 - Categorias/Grupos
3 - Lista de pedidos/identificar cliente
4 - Retornar a tela inicial
5 - Identificar cliente
6 - Histórico de vendas
7 - Operações

### O que é «Categorias e produtos Conveniência» e como funciona?

Em categorias é possível ver cada grupo de produtos à venda.
Dentro de uma categoria aparecerá os produtos pertencentes a categoria.
Selecionando um produto, é exibida a tela de seleção de quantidade.
A direita da tela é exibida a lista de pedidos, podendo editar ou excluir um produto apenas deslizando para a direita.

### O que é «Venda sem cliente identificado Conveniência» e como funciona?

Selecione uma categoria ou digite o nome do produto na barra de busca.
Selecione o produto e o adicione ao carrinho
Pressione finalizar venda.
Selecione o método de pagamento.
Informe o valor total ou parcial a ser pago.
Imprima a nota fiscal ou finalize a venda
Vídeo do processo.
Nox_AsHVAyuvwl.mp4

### O que é «Venda com cliente Identificado Conveniência» e como funciona?

Para Identificar um cliente selecione o ícone de silhueta, ou na lista de pedidos em Consumidor Final.
Em identificar cliente é possível, identificar por nome fantasia, razão social ou código do cliente.
Inserindo o código ou nome pressione a lupa para selecionar o cliente.
Selecione o produto pela categoria ou pelo nome
Selecione o produto e o adicione ao carrinho
Pressione o finalizar venda
Selecione o método de pagamento.
Insira o valor parcial ou total a ser pago.
Imprima a nota fiscal ou finalize a venda
Vídeo do processo
Nox_84yUCG87Qh.mp4

### O que é «Histórico de vendas Conveniência» e como funciona?

O Histórico de vendas é representado pelo símbolo do relógio na tela principal.
É possível visualizar todas as vendas efetuada no webPostoConveniência e no PDV principal.
Ao pressionar por um tempo, é possível reimprimir a venda ou cancelar.

### O que é «Operações Conveniência» e como funciona?

Ao pressionar o ícone de engrenagem é possível acessar o painel de operações
No painel é encontrado os seguintes itens
1 - Menu TEF
2 - Fechamento de caixa
3 -Fechamento de turno
4 - Sangria
5 - Suprimento
6 - Relatório de fechamento
7 - Relatório de vendas
8 - Sair


## WP Android > Operações Conveniência (Mobile)

### O que é «Menu TEF (PDV Android)» e como funciona?

Dentro das Configurações é possível acessar o menu TEF.
O menu TEF é onde são realizadas as configurações do TEF, da mesma forma que no PDV.
Caso seja necessário realizar a configuração, consulte o manual no link abaixo: Cadastro e Configuração (TEF)

### O que é «Fechar caixa Conveniência» e como funciona?

Em operações há a opção de fechar caixa
O fechamento de caixa encerra o caixa aberto no momento da conveniência, dando baixa e ao entrar novamente no aplicativo é aberto automaticamente outro.

### O que é «Fechar turno Conveniência» e como funciona?

Em operações há a opção de fechar turno.
Ao pressionar será mostrado um aviso de caixas abertos, e se deseja fecha-los. Fechando todos, o turno será fechado e será desconectado do Conveniência

### O que é «Sangria Conveniência» e como funciona?

Ao acessar a aba de operações, é possível realizar a sangria
É possível ver um pequeno resumo dos créditos e débitos disponíveis.
Deslizando para o lado é possível visualizar o menu de inserção dos valores para a sangria o botão de confirmação.
Comprovante de Sangria

### O que é «Suprimento Conveniência» e como funciona?

Em operações há a opção de suprimento de caixa
Em suprimento deverá ser informado o valor a ser inserido no caixa.
Comprovante de suprimento de caixa

### O que mostra o relatório «Relatório de fechamento Conveniência» e como gerá-lo?

Em operações será possível realizar o relatório de fechamento.
Será necessário a seleção de datas final e inicial do relatório.
Exemplo de relatório

### O que mostra o relatório «Relatório de vendas Conveniência» e como gerá-lo?

Acessando as operações é possível visualizar o relatório de vendas.
No relatório de vendas é necessário informar a data, funcionário e turno para impressão do relatório.
Exemplo de impressão do relatório


## WP Android

### Como fazer a configuração do webDisplay conectado ao PDV Android?

Olá! Este documento explica, de forma geral, como preparar e colocar em funcionamento o webDisplay junto ao PDV Android. Ele serve como um espelho direto das configurações do PDV, permitindo que você entenda como essa função opera. Recomendo consultar: webDisplay conectado ao WP PDV.
Vale destacar que o objetivo do webDisplay não se limita a exibir propagandas: ele também atua como complemento do atendimento.

### Como configurar «Configuração do webDisplay conectado ao PDV Android»?

1. Primeiro, abra o aplicativo no dispositivo Android que será utilizado como PDV Espelho (webDisplay) e, em seguida, configure-o IP de onde está o serviço webPostoPayServer e selecione o PDV que deseja espelhar, marcando também a opção " Utilizar modo espelho " abaixo do PDV nas configurações do (webDisplay).
2. Em seguida, abra o PDV que foi espelhado no retarguarda.
3. O PDV ( webDisplay) exibirá as informações do PDV Principal na tela porém sem a opção de selecionar, apenas visualização.
É necessário que esteja configurado o serviço do webPostoPayServer, para mais informações acesse a página https://qualityautomacao.atlassian.net/wiki/x/JwBEBQ.

### Como configurar «Configuração do webDisplay conectado ao PDV Android» (Configuração das Imagens do Banner e Produtos Sugeridos (“Leve Também”))?

No Retaguarda em Cadastros > PDV > Tela Espelhoé possível configurar as imagens dos produtos sugeridos na seção “Leve Também“ e as Imagens do Banner que serão exibidas no Display. O limite é de 5 imagens para o banner e de 10 produtos sugeridos.

### Como funciona «Visualização das Notas de Avaliação» em «Configuração do webDisplay conectado ao PDV Android»?

Na tela: webPosto Retaguarda > Movimentos > Visualizar Vendas na coluna de “ Avaliação “ contém as notas de cada venda.

### O que é «Banco de Produtos» e como funciona?

O Banco de Produtos fornece informações como descrição e imagem para produtos em diversas funcionalidades, como webContagem (Descrição dos Produtos), webPDV Android (Imagens dos Produtos), webDisplay (Imagens dos Produtos), webAutoatendimento Android (Imagens dos Produtos) e webComanda (Imagens dos Produtos). Ele permite que o sistema vincule automaticamente as imagens dos produtos aos respectivos EANs cadastrados no banco, garantindo uma atualização precisa e consistente das informações visuais e descritivas dos produtos. Para mais detalhes desses produtos, consulte os links: webPDV Android, webDisplay, webContagem e webComanda.
O acesso ao portal abaixo é exclusivo dos funcionários da Quality Automação e não há necessidade de liberação comercial.

### Como funciona «Informações sobre o Banco de Produtos» em «Banco de Produtos»?

- A atualização das imagens no webPDVAndroid ocorre automaticamente, desde que o produto possua o EAN corretamente cadastrado. Caso a atualização não ocorra, recomenda-se realizar a limpeza de cache.
- O Banco de Produtos é mantido e atualizado constantemente. Sempre que um novo EAN de um produto que ainda não existe no Banco de Produtos é cadastrado, ele é registrado em um ranking de solicitações.
- As imagens já cadastradas têm precedência sobre o Banco de Produtos, e seguem atualmente a dimensão padrão com proporção de 16:9.

### Como funciona «Alíquotas» em «Banco de Produtos»?

A partir da versão 25.7, o Banco de Produtos passa a disponibilizar informações completas de tributação vinculadas ao código de barras, incluindo alíquotas, NCM, código de receita, CFOP, PIS, ICMS, entre outros, com separação por UF. No Retaguarda, a partir da versão 25.8 é possível Sugerir a Tributação na tela de Pré-Cadastro.

### O que é «PDV Autoatendimento Android» e como funciona?

Com o PDV Autoatendimento Android é possível utilizar o aplicativo no modo Papa Filas (leitura de mesas ou comandas de abastecimento) e no modo de Pedidos.

### Como funciona «Lista de Ponto de Venda de Autoatendimento Android Homologados» em «PDV Autoatendimento Android»?

- Marca: Modelo; Link do Fabricante
- Sunmi (Tectoy): K2 Mini; TecToy - Sunmi K2 mini
- POSTech: CCL K270A; POSTech - K270A
- POSTech: K156A; POStech - K156A
- Gertec: SK210; SK210 - Gertec

### Como configurar «PDV Autoatendimento Android»?

Abaixo temos as chaves de configuração do PDV necessárias para o funcionamento do AutoAtendimento Android:

### Como funciona «Grupo RESTAURANTE - Chaves do Autoatendimento» em «PDV Autoatendimento Android»?

- Descrição: Finalidade
- RES-Código usuário para Login no Sistema de Autoatendimento: Código de referência do funcionário padrão para login no Autoatendimento.
- RES-Autoatendimento Modo Comanda: Habilita para uso de controle de comanda.

### Como configurar «PDV Autoatendimento Android» (Grupo TEF - Chaves de Configuração do PDV)?

- Descrição: Configuração
- TEF-Chave OTP conexão: Obtido no portal da Gsurf
- TEF-Ip do Servidor: IP onde está instalado o TEF e GSurf
- TEF-Número da Estabelecimento: Obtido via email com a Quality
- TEF-Número da Loja: Obtido via email com a Quality
- TEF-Número do Terminal: 00000001 - Referência do PDV que o PINPAD será conectado
- TEF-Permite Cartão Digitado: NÃO
- TEF-Porta TCP do Servidor: Padrão 4096
- TEF-Tipo da VPN utilizada.
- TEF-Tipo de Gerenciador TEF: SITEF

### Como funciona «Grupo NFCE - Chaves para emissão de cupom» em «PDV Autoatendimento Android»?

Para emitir o cupom no autotendimento android será necessário configurar as seguintes chaves de pista:
- NFCE-Utiliza Nfce: Habilita a função para utilizar emissão NFCE
- NFCE-Serie do certificado: Informar número do certificado
- NFCE-Serie Nfce: Informar série do cupom (sugestão: cada PDV deverá possuir seu próprio sequencial)
- NFCE-ID do Código de Segurança do Contribuinte: 00001
- NFCE-CSC(Código de Segurança do Contribuinte): Informar o CST do cliente
- NFCE-Ambiente webservice(Producao 1 - Homologacao 2): 1 - Tipo 1 será para enviar como produção.
OBS: Para emitir cupom no autoatendimento android é obrigatório estar configurado o webPostoFiscalServer

### Como funciona «Instalação do serviço webPostoPayServer» em «PDV Autoatendimento Android»?

Realizar o download do “SetupPDVServiços” e marcar a opção “webPostoPayServer” e seguir o procedimento abaixo.
1. Realizar o download do SetupPDVServiços da versão adequada no FTP.
2. Selecione o serviço “webPostoPayServer” e clique em “Avançar”.
3. Clique em “Instalar”.
4. Clique em Concluir pra sair do Instalador.
5. Aguarde o downloaddo serviço.
6. Após Concluir a instalação, em Quality > Servicesexecutar o “instalar_servico.bat”.
7. Em Serviços, agora existirá o webPostoPayServer.

### Como funciona «Configurando o app webAutoatendimento» em «PDV Autoatendimento Android»?

Para instalar o app no Totem faça o download do apk correspondente ao modelo do equipamento de autoatendimento.
1. Clique no ícone no canto superior esquerdo para abrir as configurações de IP e carregar as configurações do PDV.
2. Digite a senha de suporte para acessar as configurações: SENHA = ANO - MES - DIA - HORA.
3. Clique em Digitar IP.
4. Após isso digite o IP da máquina onde está instalado o serviço “webPostoPayServer”.
5. Selecione o PDV correspondente ao Autoatendimento Android, garantindo que as chaves de configuração estejam devidamente definidas.


## WP Android > PDV Autoatendimento Android

### O que é «Menu Autoatendimento - Cadastro do cardápio do totem no Retaguarda» e como funciona?

Disponível a partir da versão: Retaguarda 26.10.1 | Módulo: Retaguarda > Utilitários > Cadastros > Menu Autoatendimento | Referências: QP-40275 - Getting issue details... STATUS (cadastro) e QP-40276 - Getting issue details... STATUS (integração)
Status das demandas: QP-40275 e QP-40276 estão em Homologação. O uso do cardápio no totem está documentado na página Autoatendimento Android - Novo fluxo do pedido (Rede Millennium).

### O que é «Menu Autoatendimento - Cadastro do cardápio do totem no Retaguarda»?

Objetivo: cadastrar no Retaguarda o cardápio (menu) do totem de autoatendimento: as categorias exibidas no totem, as subcategorias de cada categoria, os produtos de cada subcategoria e os PDVs (totens) que usam o cardápio. O cardápio é enviado ao PDV pelo Integra e carregado pelo totem.
Quando utilizar: ao implantar o totem de autoatendimento com a tela de categorias (novo fluxo da Rede Millennium), ao incluir/retirar produtos do totem ou ao reorganizar categorias e subcategorias.

### Quais são os benefícios de «Menu Autoatendimento - Cadastro do cardápio do totem no Retaguarda»?

- O totem passa a exibir os produtos organizados por categoria e subcategoria, na ordem definida no cadastro.
- Um mesmo cardápio pode ser usado em vários PDVs (totens).
- Permite cardápio por dia da semana (cardápio semanal).
- Alterações feitas no Retaguarda chegam ao totem pela integração, sem configurar produto a produto no equipamento.

### Quais são os pré-requisitos de «Menu Autoatendimento - Cadastro do cardápio do totem no Retaguarda»?

- Retaguarda na versão 26.10.1 ou superior e Integra (IntegraWebService) atualizado.
- PDV do totem cadastrado (PDV Autoatendimento Android).
- Produtos cadastrados, ativos, com preço e saldo no estoque do PDV.
- Para enviar a observação do item à cozinha: produto com impressora de disparo vinculada.

### Como acessar «Menu Autoatendimento - Cadastro do cardápio do totem no Retaguarda»?

Menu no sistema: Retaguarda > Utilitários > Cadastros > Menu Autoatendimento
Link de acesso: não se aplica (rotina interna do Retaguarda webPosto).
Perfil necessário: usuário com acesso ao menu Utilitários > Cadastros do Retaguarda.
Observação: o cadastro do cardápio normalmente é feito pela equipe de implantação ou pelo gestor do posto. Após salvar, aguarde a integração e use Atualizar cardápio e configurações no totem.

### Qual é o resumo rápido para usar «Menu Autoatendimento - Cadastro do cardápio do totem no Retaguarda»?

Fluxo resumido:
[Utilitários > Cadastros > Menu Autoatendimento] > [Incluir] > [Aba Dados] > [Aba Categoria: categorias, subcategorias e itens] > [Aba PDV: vincular totens] > [Salvar] > [Atualizar cardápio no totem]
- 1: Ação: Clique em Incluir e preencha Descrição e Ativo (e, se usar, o cardápio semanal).; Resultado esperado: Cardápio criado com a referência gerada pelo sistema.
- 2: Ação: Na aba Categoria, inclua as categorias, as subcategorias de cada uma e os produtos de cada subcategoria.; Resultado esperado: Estrutura do cardápio montada na ordem desejada.
- 3: Ação: Na aba PDV, marque os totens e clique em Salvar ().; Resultado esperado: Cardápio integrado aos PDVs e exibido no totem após a atualização.

### Como funciona «Consultar e incluir um cardápio» em «Menu Autoatendimento - Cadastro do cardápio do totem no Retaguarda»?

1. Acesse Utilitários > Cadastros > Menu Autoatendimento.
2. Use Consultar por / Campo e clique em Pesquisar. O grid mostra Referência, Descrição, Cardápio semanal e Ativo.
3. Clique em Incluir para criar um cardápio, ou selecione um e clique em Alterar / Excluir.
Print da tela:

### Como funciona «Aba Dados» em «Menu Autoatendimento - Cadastro do cardápio do totem no Retaguarda»?

1. Referência: gerada pelo sistema.
2. Descrição: nome do cardápio (ex.: “Cardápio Loja”).
3. Ativo: marque para que o cardápio seja usado pelo totem.
4. Utilizar cardápio semanal: marque e selecione os dias da semana (Segunda a Domingo) em que esse cardápio vale.
Print da tela:

### O que é «Autoatendimento Android - Novo fluxo do pedido» e como funciona?

Disponível a partir da versão: webAutoAtendimento (APK Android) e serviço Pay da versão 26.10.1 | Módulo: Totem de autoatendimento (Android) | Referências: QP-40277 - Getting issue details... STATUS, QP-40448 - Getting issue details... STATUS, QP-40449 - Getting issue details... STATUS

### O que é «Autoatendimento Android - Novo fluxo do pedido»?

Objetivo: apresentar o novo fluxo do totem de autoatendimento: escolha do tipo de pedido ( Para comer aqui / Levar), cardápio por categorias e subcategorias com pesquisa, montagem do produto com complementos e observação, carrinho, identificação, pagamento e pedido confirmado.
Quando utilizar: na operação e no treinamento dos totens de autoatendimento Android (ex.: Sunmi K2 Mini, JTZ270) que usam o cardápio cadastrado no Retaguarda (Menu Autoatendimento).

### Quais são os benefícios de «Autoatendimento Android - Novo fluxo do pedido»?

- Pedido mais rápido e intuitivo para o cliente, com navegação por categorias, filtros por subcategoria e pesquisa.
- A cozinha recebe a modalidade de consumo (Para comer aqui / Levar) e a observação de cada item.
- Comprovante impresso direto, sem perguntar ao cliente, eliminando um gargalo no balcão.
- Número do pedido exibido ao final para acompanhamento no painel.
- Tratamento de pagamento recusado e de PIX expirado, com opção de tentar de novo ou trocar a forma de pagamento.

### Quais são os pré-requisitos de «Autoatendimento Android - Novo fluxo do pedido»?

- APK do webAutoAtendimento e serviço (Pay) na versão 26.10.1 ou superior.
- Cardápio ativo vinculado ao PDV do totem (Retaguarda > Utilitários > Cadastros > Menu Autoatendimento), quando o totem usa tela de categorias.
- Chave do PDV AUTOATENDIMENTO_EXIBE_CATEGORIA configurada (SIM = tela de categorias; NÃO = leitura por código de barras).
- Formas de pagamento e impressoras de disparo configuradas para o PDV.

### Como acessar «Autoatendimento Android - Novo fluxo do pedido»?

Menu no sistema: Totem de autoatendimento > tela inicial > Começar pedido
Link de acesso: não se aplica (aplicativo instalado no totem).
Perfil necessário: cliente final (consumidor). A configuração do totem é feita pelo suporte/implantação.
Observação: após alterar o cardápio ou as chaves do PDV, use Configurações > Atualizar cardápio e configurações no totem.

### Qual é o resumo rápido para usar «Autoatendimento Android - Novo fluxo do pedido»?

Fluxo resumido:
[Começar pedido] > [Para comer aqui / Levar] > [Escolher produtos no cardápio] > [Conferir item + observação] > [Carrinho] > [Identificação] > [Pagamento] > [Pedido confirmado]
- 1: Ação: Toque em Começar pedido e escolha Para comer aqui ou Levar.; Resultado esperado: Abre o cardápio por categorias.
- 2: Ação: Escolha os produtos (categorias, subcategorias ou pesquisa), confira cada item e siga ao carrinho.; Resultado esperado: Carrinho com os itens, observações e total.
- 3: Ação: Informe o nome (e CPF/CNPJ, opcional), escolha a forma de pagamento e pague.; Resultado esperado: “Pedido confirmado!” com o número do pedido; comprovante impresso e totem volta ao início.

### Como funciona «Início e tipo de pedido» em «Autoatendimento Android - Novo fluxo do pedido»?

1. Na tela inicial, toque em Começar pedido.
2. Em Como você prefere seu pedido?, escolha Para comer aqui ou Levar. Voltar ao início retorna sem abrir pedido.
3. A modalidade escolhida segue para o pedido da cozinha em cada item.
Print da tela:

### Como funciona «Cardápio: categorias, subcategorias e pesquisa» em «Autoatendimento Android - Novo fluxo do pedido»?

1. As categorias aparecem na lateral, na ordem do cadastro. Toque em uma categoria para ver seus produtos.
2. Ao abrir uma categoria, nenhuma subcategoria vem marcada e todos os produtos são exibidos.
3. Toque em uma subcategoria (filtro no topo) para ver só os produtos dela; toque de novo para desmarcar e voltar à lista completa.
4. Use o campo de pesquisa no topo para buscar pelo nome (ex.: “Coca” mostra “8 produtos encontrados”). Toque no X para limpar.
5. Toque no produto ou no “+” para adicioná-lo.
Print da tela:


## WP Android

### O que é «Imagens não carregam depois de configurado corretamente» e como funciona?

Quando o dispositivo android já em uso pelo funcionário e as imagens já carregadas e posteriormente não exibirem mais (todas), o usuário deverá verificar se a data e hora do dispositivo está anterior a 17/12/2024, onde o android utiliza um protocolo de certificação (não pertence ao webPosto) para carregamento das imagens. Com isso alguns dispositivos homologados ao reiniciar ou tiveram queda de energia podem voltar com a data e hora de fábrica, com isso as imagens não carregam.
Também não é apontado erro no log do webPostoPayServer ou na tela de qualquer android.
Para retornar a exibir as imagens deverá corrigir a data e hora atual dos dispositivo fechar e abrir o webPdvAndroid, webAutoatendimento e webComanda.
Exemplo do ocorrido no webAutoatendimento e demais androids homologados no webPosto:
rustdesk_HHbM08L7NA.mp4

