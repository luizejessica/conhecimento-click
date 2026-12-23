# webPosto - WP Frota - Perguntas e Respostas


## WP Frota

### O que é «WP Frota» e como funciona?

Acesse o webFrota
- WP Frota.
- Acesso do cliente (WP Frota)
- WP Frota: Menus
- Ordem de Abastecimento (WP Frota e WP PostoAbastece)

### O que é «WP Frota» e como funciona?

O webFrota é uma ferramenta de otimização da rotina de trabalho, de comunicação ágil e eficaz entre o posto e o cliente final. Traz facilidade de acesso a relatórios, boletos, notas e etc. Além de cadastro de veículos e motoristas da frota.
Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como funciona «Liberação Comercial» em «WP Frota»?

Para utilizar o webFrota é necessário realizar a liberação feita pelo setor comercial.

### Como funciona «Liberação de acesso» em «WP Frota»?

Com a filial liberada para utilizar o módulo webFrota, o próximo passo é o posto liberar os clientes que podem usufruir do recurso. No webPosto, basta acessar o menu Cadastro > Clientes, buscar o cliente e selecionar a opção Usa Frota.


## WP Frota > WP Frota.

### O que é «Histórico de Consumo - Coluna Anexos (fotos e assinaturas do PAY) no webFrota» e como funciona?

Módulo: webFrota > Relatório > Histórico Consumo | Configuração: Retaguarda > Administração > Rede > Financeiro | Referências: QP-39516 - Getting issue details... STATUS (coluna Anexos) e QP-39552 - Getting issue details... STATUS (parâmetro da rede)

### O que é «Histórico de Consumo - Coluna Anexos (fotos e assinaturas do PAY) no webFrota»?

Objetivo: permitir que o cliente da frota baixe, pelo webFrota, os anexos da venda registrados no PAY no momento do abastecimento — fotos (ex.: placa do veículo) e assinaturas da promissória — a partir da nova coluna Anexos do relatório Histórico Consumo.
Quando utilizar: quando o dono da frota precisa confirmar se o veículo abastecido realmente pertence à empresa ou conferir a assinatura do motorista na venda a prazo. Antes, essas imagens só ficavam disponíveis no Retaguarda do posto.

### Quais são os benefícios de «Histórico de Consumo - Coluna Anexos (fotos e assinaturas do PAY) no webFrota»?

- O cliente da frota confere sozinho a foto e a assinatura de cada abastecimento, sem precisar pedir ao posto.
- Mais segurança contra abastecimentos indevidos em veículos que não são da frota.
- Download organizado: os anexos de cada venda são salvos numa pasta própria, com data e hora.
- O posto decide, por rede, se libera ou não essa informação no webFrota.

### Quais são os pré-requisitos de «Histórico de Consumo - Coluna Anexos (fotos e assinaturas do PAY) no webFrota»?

- Parâmetro Permitir exibição de anexos da venda no webFrota marcado no Retaguarda (Administração > Rede > Financeiro).
- Vendas com anexos gravados pelo PAY: fotos (tipo 60) e/ou assinaturas (tipo 47). Outros tipos de arquivo não são exibidos.
- Acesso do cliente ao webFrota.
- Navegador: Chrome ou Edge (salva direto na pasta escolhida) ou Firefox (baixa um arquivo.zip).

### Como acessar «Histórico de Consumo - Coluna Anexos (fotos e assinaturas do PAY) no webFrota»?

Menu no sistema: webFrota > Relatório > Histórico Consumo > coluna Anexos
Configuração (posto): Retaguarda > Administração > Rede > Financeiro > Permitir exibição de anexos da venda no webFrota
Link de acesso: portal do webFrota (o mesmo usado pelo cliente para consultar o histórico de consumo).
Perfil necessário: usuário do webFrota com acesso ao menu Relatório > Histórico Consumo. A liberação do parâmetro é feita no Retaguarda pelo posto.
Print da tela:
Observação: a QP cita o relatório “Notas Emitidas”, mas a implementação foi feita em Relatório > Histórico Consumo, porque as fotos e assinaturas ficam ligadas à venda (títulos a receber), e não às notas de saída.

### Qual é o resumo rápido para usar «Histórico de Consumo - Coluna Anexos (fotos e assinaturas do PAY) no webFrota»?

Fluxo resumido:
[Relatório > Histórico Consumo] > [Filtrar período/cliente] > [Clicar no ícone da coluna Anexos] > [Escolher a pasta e permitir] > [Anexos salvos]
- 1: Ação: Acesse Relatório > Histórico Consumo e filtre o período.; Resultado esperado: A lista de vendas mostra a coluna Anexos, antes de Ações.
- 2: Ação: Clique no ícone de download da venda desejada (“Baixar anexos”).; Resultado esperado: Chrome/Edge: abre o seletor de pasta. Firefox: baixa um.zip.
- 3: Ação: Escolha a pasta, clique em Selecionar pasta e em Permitir.; Resultado esperado: Aviso “Anexos salvos com sucesso.” e pasta Arquivos dd-mm-aa_hh-mm-ss criada com as imagens.

### Como funciona «Liberar o parâmetro no Retaguarda (posto)» em «Histórico de Consumo - Coluna Anexos (fotos e assinaturas do PAY) no webFrota»?

1. No Retaguarda, acesse Administração > Rede > Financeiro.
2. Marque Permitir exibição de anexos da venda no webFrota e salve.
3. O cliente deve fechar e abrir de novo o Histórico Consumo (ou recarregar a página) para a coluna aparecer.

### Como funciona «Consultar as vendas no Histórico Consumo» em «Histórico de Consumo - Coluna Anexos (fotos e assinaturas do PAY) no webFrota»?

1. No webFrota, acesse Relatório > Histórico Consumo.
2. Clique no filtro (funil), informe o Cliente e o Período de Data e clique em Filtrar.
3. A coluna Anexos aparece entre Posto e Ações.
Print da tela:


## WP Frota

### O que é «Acesso do cliente (WP Frota)» e como funciona?

Após a liberação do cliente final para utilizar o webFrota, basta ele efetuar o cadastro e o primeiro acesso. Para se cadastrar o cliente precisa acessar o sistema do webFrota, através do link, clicar em [Criar conta] e preencher com as informações solicitadas.
Ao informar o CPF/CNPJ, automaticamente o sistema já irá trazer a Rede que aquele cliente está cadastrado. Nos campos “Usuário” e “Senha” é onde o cliente irá preencher com suas informações de login, para acessos futuros.
No primeiro acesso, o sistema disponibiliza um breve tutorial de 10 passos, mostrando algumas particularidades do sistema. No lado esquerdo da tela estão os menus e ao centro a dashboard, com algumas informações cadastradas.

### O que é «WP Frota: Menus» e como funciona?

Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como funciona «Home» em «WP Frota: Menus»?

Acesso a tela principal e dashboard do sistema, o histórico de consumo facilita a visualização das Vendas ou Litragem por período, de acordo com o filtro que desejar.

### Como funciona «Veículos» em «WP Frota: Menus»?

Aqui o cliente pode cadastrar os veículos de sua frota, limitar o valor e litragem que os veículos podem abastecer e definir dias da semana para abastecimento bem como centro de custo de cada veículo.

### Como funciona «Motoristas» em «WP Frota: Menus»?

Neste menu o cliente irá cadastrar os motoristas, definir senha de cada um e se possível vincular veículos a cada um deles, ou deixar em aberto para vincular no momento da baixa.

### Como funciona «Centro de Custo» em «WP Frota: Menus»?

O cliente pode cadastrar quantos centros de custo desejar e vincular aos veículos, a ser utilizado para organizar o faturamento quando necessário por centro de custo.

### Como funciona «Usuários» em «WP Frota: Menus»?

O cliente pode editar suas preferências de usuário e cadastrar novos usuários.
O primeiro usuário criado possui acesso total à lista de permissões, exibida em formato de múltipla seleção, permitindo que ele configure suas próprias permissões e defina quais estarão disponíveis para os demais usuários do portal.

### Como funciona «Ordem de Abastecimento» em «WP Frota: Menus»?

Na opção Ordem de Abastecimento é possível criar ordens para serem utilizadas pelos motoristas vinculados a Rede no app webPosto Abastece.

### Como funciona «Relatórios» em «WP Frota: Menus»?

1. Histórico de consumo: o cliente poderá visualizar o consumo dos veículos de sua frota, podendo classificar por centro de custo, veículos, motoristas, etc.
2. Duplicatas: o cliente tem acesso a todas as duplicatas lançadas para o sistema, podendo efetuar o pagamento, caso já tenha sido emitido boleto.
3. Notas emitidas: o cliente pode visualizar todas NFCe's lançadas em seu nome, podendo imprimir ou gerar o XML da mesma.
4. Auditoria: possibilitam verificar todas as operações de cada usuário do sistema deste cliente.

### O que é «Ordem de Abastecimento (WP Frota e WP PostoAbastece)» e como funciona?

Para utilizar a validação da Ordem de Abastecimento utilizando o app webPosto Abastece de forma obrigatória são necessárias algumas configurações no Retaguarda.

### Como funciona «Cadastro de Cliente» em «Ordem de Abastecimento (WP Frota e WP PostoAbastece)»?

Será necessário marcar as opções Exige Ordem Abastecimento e Exige QR Code.

### Como funciona «Vincular o APP webPostoAbastece ao cadastro de Motorista» em «Ordem de Abastecimento (WP Frota e WP PostoAbastece)»?

No app clique na opção Vincular e faça a leitura do QR do webFrota.

### Como funciona «Utilizando a Ordem de Abastecimento sem o APP» em «Ordem de Abastecimento (WP Frota e WP PostoAbastece)»?

No webFrota ao criar a ordem de abastecimento marque a opção Permite Validação sem App.
A opção de “Tanque Cheio” só irá aparecer caso a capacidade do tanque no cadastro de Veículo do webFrota estiver configurada.
No cadastro de cliente não é necessário marcar nenhuma opção de Identificação na aba Frota.
No webPosto PDV ao identificar o Motorista e a placa, e Fechar a Venda, selecione a opção Carteira Digital e webPostoAbastece, e irá abrir a lista de Ordens de abastecimento disponíveis.

### Como funciona «Flag "Exige Ordem WebFrota" — Cadastro de Cliente» em «Ordem de Abastecimento (WP Frota e WP PostoAbastece)»?

No cadastro de Cliente, aba Frota, existe o campo Exige Ordem WebFrota. Quando essa flag está marcada, o PDV passa a validar se o número informado no campo Ordem de Abastecimento — na tela de Dados da Venda — existe e está disponível no WebFrota (ordem interna, sem uso do aplicativo).

### Como funciona «Consulta de Ordens de Abastecimento no PDV» em «Ordem de Abastecimento (WP Frota e WP PostoAbastece)»?

Na tela de Dados da Venda, há um botão ao lado do campo Ordem de Abastecimento que permite consultar as ordens disponíveis. Ao acioná-lo, o sistema exibe um grid com as ordens filtradas pela combinação de Cliente + Motorista + Produto selecionados.
O botão é exibido somente quando todas as condições abaixo são atendidas:
- Cliente informado
- Motorista informado
- Placa informada
- Cliente configurado com "Utiliza frota"
Validação da Ordem Selecionada
Ao selecionar uma ordem no grid, o PDV executa as mesmas validações aplicadas às ordens de abastecimento. Se já houver itens na venda, o sistema verifica se os produtos da venda constam na ordem selecionada. Caso algum produto não seja permitido pela ordem, o PDV bloqueia a operação conforme a regra vigente.
Integração com o Banco Local do PDV
A funcionalidade consome a validação configurada no cadastro de Cliente ( Frota > Exige Ordem WebFrota), integrando essa regra ao banco local do PDV. Com a flag ativa, ao sair do campo de ordem ou navegar para outro campo/botão da tela, o PDV verifica automaticamente se o número digitado corresponde a uma ordem válida e ainda disponível no WebFrota.

