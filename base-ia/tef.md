# webPosto - TEF - Perguntas e Respostas


## TEF

### O que é «TEF» e como funciona?

- Cadastro e Configuração (TEF)
- Instalação VPN Gsurf para TEF hospedado
- Configuração de TEF Móvel
- Adquirentes e Cartões (TEF)
- Pix / TEF - Bancos e Dados para Configuração
- TEF de Terceiros
- Revenda / TEF

### Como fazer o cadastro e Configuração?

Primeiro, necessário enviar e-mail para tef@webposto.com.br
Pode entrar em contato com o comercial da QUALITY (27) 3062-5275 solicitando informações do contrato TEF.
ou dependendo da localidade, pode entrar em contato com a revenda da sua região. ( O contato será passado pelo comercial).
Com o contrato fechado, o comercial da quality vai passar uma planilha para preencher com as seguintes informações
- Razão Social;
- CNPJ;
- Endereço Completo do Cliente;
- Email;
- Adquirente que o cliente irá utilizar;
- Número Lógico ou número do estabelecimento das adquirentes;
- Informar multibandeira (que bandeira vai passar na adquirente);
- Quantidade de Pinpads para quantidades de OTP(contando com aparelhos que vão utilizar WebpostoPay).
OBSERVAÇÂO: É extremamente importante informar se o cliente utiliza algum sistema de TEF (Transferência Eletrônica de Fundos) de outra empresa no estabelecimento.
É essencial considerar esta informação ao prestar suporte ou realizar qualquer tipo de integração ou manutenção nos sistemas do cliente.
Pontos a serem observados:
Compatibilidade: Verificar a compatibilidade entre nossos sistemas e o TEF da empresa utilizada pelo cliente.
Duplicação de cnpj: autorizando a duplicação do cnpj em nosso servidor sitef ( Prazo de até 2 dias úteis para a liberação).
Suporte Técnico: Quaisquer questões técnicas relacionadas ao TEF devem ser direcionadas ao suporte da empresa fornecedora do TEF.
Imagem da planilha
Se alguma adquirente solicitar algumas informações sobre o tef da Quality, informe os dados abaixo.
Empresa: Quality Automação
Sistema: WebPosto
TEF: Sitef Software Express
Comunicação: Via VPN
https://youtu.be/_CltL35-fXk
Configuração utilizando os dados recebidos do email
Depois de receber o email do solicitante com os dados do tef, com o nome, adquirente e quantidade de terminais (pinpad), vai ser criado pelo setor responsável, um cadastro na sitef para inserir esses dados de adquirentes e cartões que o solicitante informou e vai ser criado as OTP com base na quantidade de pinpad.

### Como configurar «Cadastro e Configuração»?

A seguir, quais chaves de configuração são necessárias para o TEF funcionar.
O Número da Loja e o Número do Estabelecimento são informados pela Quality depois do Cadastro da empresa no TEF.
O Número do Terminal deve ser preenchido sequencial com 8 dígitos, EX: PDV 001 = 00000001, PDV 002 = 00000002 e PDV 012 = 00000012.

### Como funciona «Principais chaves para o Sistema do TEF se comunicar com o PDV» em «Cadastro e Configuração»?

PDV-Utiliza TEF: Sim TEF-Número da Loja: 00001234 - ( Via email pelo comercial Quality) TEF-Número da Estabelecimento: 00001234 - ( Via email pelo comercial Quality ) TEF-Número do Terminal: 00000001 TEF-Tipo de Gerenciador TEF: SITEF TEF-Porta TCP do Servidor: 4096 ( Padrão) TEF-Ip do Servidor: 127.0.0.1 (Padrão)
https://www.youtube.com/watch?v=cU3jtMXh824

### Como funciona «Instalação do TEF» em «Cadastro e Configuração»?

Deve ser instalado a VPN da Gsurf para cada computador que for utilizar o TEF.Instalação VPN Gsurf para TEF hospedado
Telefones de contato da GSurf (48) 3254-8700 / (48) 3181-0033
No PDV deve ser instalado o PINPAD. Primeiro é preciso baixar as DLLs e o Clisitef.ini que estão no FTP
OBS: Sempre utilize as DLLS atualizadas, até o momento, a mais nova é a clisitef-7.0.117.93.r3-Producao-Win32
As DLLS baixadas devem ser extraídas para a pasta C:\Quality\interface\. Depois, é necessário alterar o arquivo C:\Quality\interface\CliSiTef.ini e colocar o código da [porta COM] que foi instalado o PINPAD.

### Como funciona «Testando a Conexão do TEF» em «Cadastro e Configuração»?

No PDV, basta entrar no Menu - [Alt]+[A] (Funções TEF) e fazer um teste de comunicação e dar carga nas tabelas.
https://youtu.be/S-F_owWOHko

### Como fazer a instalação VPN Gsurf para TEF hospedado?

Primeiro passo é fazer o download de 2 arquivos:
- certificado.zip - https://gsurf.com.br/lib/win/certificado.zip
- gsclient.zip - https://gsurf.com.br/lib/win/gsclient.zip
Cada arquivo possui seu próprio manual de como instalar.

### Como funciona «Instalar o certificado» em «Instalação VPN Gsurf para TEF hospedado»?

Executar o arquivo InstaladorGSurf.exe, esse arquivo irá abrir o prompt de comando do Windows, solicitando as informações a seguir:
- [Usuário]: disponibilizado pela Quality - mesmo usuário usado para entrar no site da GSurf;
- [Senha]: essa senha é disponibilizada pela Quality, é a mesma senha usada para entrar no site da GSurf;
- [Chave OTP]: Necessário entrar no site da GSurf e pesquisar o cliente que irá instalar o TEF.
após digitar cada etapa citada acima pressionar ENTER.
Pesquisando cliente no site da GSurf:
Pegando a chave OTP no site da GSurf, válido somente para Terminais Ativos e do Tipo Windows/Linux:
Após digitar a chave OTP - (Hospedado Windows/Linux) pressionar [ENTER], e irá aparecer a mensagem:
Instalação do Certificado Efetuada com sucesso...
Pronto certificado instalado!!!

### Como funciona «Instalando o GSClient» em «Instalação VPN Gsurf para TEF hospedado»?

Executar o arquivo Setup.exe dentro da pasta GSClient:
Após executar o arquivo setup.exe, avançar até a tela de Configuração de Conexão e preencher somente o campo Serviço com a informação sitef:
[IP] - Endereço IP do servidor onde está sendo executado o software GSServer. Se você não possui este serviço instalado em sua rede, deixar EM BRANCO
[Serviço] - O nome do serviço a ser utilizado (informado pela GSURF) - usar "sitef"(Em Minúsculo e sem Aspas).
[Porta] - Porta aberta localmente. Deixando em branco irá assumir a porta padrão 4096.
Ao término da configuração de conexão preenchendo somente o serviço com SITEF, clicar em avançar até finalizar a instalação. Quando finalizar a instalação será necessário iniciar o Serviço da GSurf:
Dois processos serão iniciados e podem ser vistos pelo "Gerenciador de Tarefas do Windows":
GSCliCom.exe- Responsável comunicação segura GSCliSvc.exe - Responsável pelo serviço
Após toda instalação da GSurf será criado uma pasta em C:\GSurfSSL, contendo todos os arquivos da instalação. Instalação concluída, agora basta prosseguir com a configuração do TEF no WebpostoPDV.

### Como fazer a configuração de TEF Móvel?

Para utilizar o TEF Móvel, é necessário possuir a maquininha de modelo POS GPOS700, 720 da REDE ou fornecida diretamente pela Gertec, que é própria para TEF, ela não possui sistema de pagamento direto sendo necessário ter instalado o webPostoPay.
Configurações no Cadastro de PDV necessárias para o funcionamento:
[PDV-Utiliza TEF] = SIM [TEF-Chave OTP conexão] = OTP da gsurf ( obs: no site da gsurf tem que está Hospedado para Android). [TEF-Ip do Servidor] = 127.0.0.1 [TEF-Número da Estabelecimento] = código loja Sitef [TEF-Número da Loja] = código loja Sitef [TEF-Número do Terminal] = sequência de sete 0's + numero do pdv (EX: PDV1 = 00000001) [TEF-Porta TCP do Servidor] = 4096 [TEF-Tipo da VPN utilizada] = GSURF [TEF-Tipo de Gerenciador TEF] = SITEF
Feito as configurações, acesse a maquininha e carregue as configurações.
Carregado as configurações logue, no Pay, vá em opções e selecione o menu Tef
Após isso selecione TESTE DE COMUNICAÇÃO > em seguida CARGA FORÇADA DE TABELAS NO PINPAD. finalizando a configuração.

### O que é «Adquirentes e Cartões» e como funciona?

Esse informativo é para orientar sobre os principais cartões utilizados no TEF da sitef express.
Vai apresentar nome do cartão, o código e como é a imagem do cadastro na sitef express
Multi-bandeira - são módulos que passam bandeiras como Master, elo, visa etc
Essas informações serão atualizadas ao passar do tempo.
VEJA O VÍDEO ABAIXO DE APRESENTAÇÃO DA PAGINA
https://youtu.be/dXOuK2pdePk
Esses códigos são fornecidos pelas autorizadoras dos cartões para o cliente.
Quando o cliente entra em contato com alguma adquirente de cartão, e informa que vai utilizar tef, ( no nosso caso é o TEF da Sitef soft express), é combinado qual o cnpj, valor e conta bancaria.
Com essas informações, é passado um código lógico para o cliente encaminhar para empresa, que é responsável do suporte do TEF ( Nesse caso a Quality).
OBS: Cada adquirente tem um jeito de passar o código para o cliente, pode ser por portal, email, WhatsApp.
E quando é configurado no portal da SITEF, não tem cadastro de valores, não seleciona conta bancaria e nem visualiza em qual cnpj ou a conta que está caindo as transações.
Configuração no portal SITEF é para cadastro de números lógicos, roteamento de bandeiras, associação de produtos.
Importante
Quando for solicitar um tipo de cartão, pergunte a autorizadora do cartão em qual módulo ele transaciona no TEF da SITEF SOFTEXPRESS.

### Como funciona «ADIQ ( Multi-bandeira, Inovepay)» em «Adquirentes e Cartões»?

Associação de Combustível: Não
Multi-bandeira (Crédito / Débito): Sim
Atualmente ele transaciona os cartões: Multi-bandeira, Inovepay
Dados e códigos Solicitados ( CÓD. ESTABELECIMENTO e ID CHECKOUT (E-COMMERCE))
EXEMPLO
CÓD. ESTABELECIMENTO = 017006491031080
ID CHECKOUT (E-COMMERCE) = Não precisa preencher
Imagem abaixo como é inserido na sitef

### Como funciona «BIN ( Multi-Bandeira, Sicredi)» em «Adquirentes e Cartões»?

Associação de Combustível: Não
Multi-bandeira (Crédito / Débito): Sim
Atualmente ele transaciona os cartões: Multi-bandeira, Sicredi
Dados e códigos Solicitados ( CÓD. ESTABELECIMENTO e TERMINAL VIRTUAL)
EXEMPLO
CÓD. ESTABELECIMENTO = 91750372
TERMINAL VIRTUAL = TFl13595
Imagem abaixo como é inserido na sitef

### Como funciona «CARDSE ( Ticket log/GoodCard, PIX, PicPay, Senff, GreenCard, Wizeo e Pluxee, TruckPag, Flex Frota ETC…)» em «Adquirentes e Cartões»?

Obs: Este módulo contém varias autorizadoras
https://youtu.be/o75uXhMUP5I
Associação de Combustível: Sim
Multi-bandeira (Crédito / Débito): Não
Cartão Especifico no Multi-bandeira: Sim ( GoodCard, Greencard, Verocard, Senff, Megavale, Volus, PicPay Adquirencia)
Atualmente ele transaciona os cartões:
Accentiv, Aspeb, Ticket Log, Goldi Card, Fleet Card, Day Card, Green Card Frota, Verde Card, Good Card, JGV, RVCards, Rede Use, SoftLab, NuCash, Veloe, IzPay, Banco Pan, Wizeo, Pluxee, Valorem, Vee PassePag LivCard Mercado Pago MoneyPag BorbaNet Soul Pay Zoop Sled Tecpay Linx iti(itau) SocialPay RedePay JCN Verocard Fancard http://Pag.Ai Sub CredPag XPago TruckPag FixPay ConPay BeeVale PulsarPay Audax BrinksPay SiapNet PicPay CD Mooz Wenov Acqio ABM Cash PagSeguro-PagBank Meu Vale Vegascard Bk Bank Oro Card Ideal Uauh ConnectyPay Brasil Cash ZoomPay Ebanx AME Digital 008 Card Lift SC3 PayNet UpBrasil Bamex BelloCard Sem Parar > CTF Frota ViaSoft Cash Berti ComproPay PayGo Zema Nova Era Wynk Pay Face Sysprocard SenffMultibandeira Senff SomaPay Rappi Banco 24 Horas Bracov Valecon Card Famili Card Hello Conductor Cornershop FastPay Ticket Convenix Infocards BsCash http://Pag.Ai Adquirente Bitz Gopoints Compusis Intellisys BigCard CSE Volus Mury…
Dados e códigos Solicitados
Alguns códigos de estabelecimentos, são preenchidos automaticamente, outros são preenchidos com Zero + CNPJ, e outros, são uma quantidade de caracteres e completando o espaço com Zeros.
Alguns cartões que passam dentro de autorizadoras
PLUXEE passa dentro do WIZEO
ONECARD passa dentro do COMPUSIS
FLEX FROTA passa dentro do REDE USE
NUTRICARD passa dentro do BONUSCRED-NUTRICARD
VELOZCARD passa dentro do ORGPAY
ROTACARD passa dentro do GREEN CARD

### Como funciona «CIELO ( Multi-bandeira, Alelo e Veloe Go, Visa Flex Card)» em «Adquirentes e Cartões»?

https://youtu.be/98xWzmCE_HQ
Associação de Combustível: Não
Multi-bandeira (Crédito / Débito): Sim
Cartão Especifico no Multi-bandeira: Sim ( ALELO)
Atualmente ele transaciona os cartões: Multi-bandeira, Alelo Auto, Alelo Alimentação, Alelo Beneficio, Alelo Refeição, Flex car visa vale, Sodexo, VR
Dados e códigos Solicitados ( TERMINAL LÓGICO)
EXEMPLO
Os números fornecidos pela Cielo “ TERMINAL LÓGICO”, tem um padrão para utilizar no tef.
Ele sempre começa com 41 ou 42, e vem entre 8 a 9 caracteres, fora isso é para POS
41121489 ou 41121489-3
42121489 ou 41121489-8
Imagem abaixo como é inserido na sitef
Observações Importantes
Até o momento, no tef, os cartões ALELOS só transacionam no modulo da CIELO na sitef express.
Precisa solicitar uma carga full da cielo.
Para solicitar, precisa preencher os dados abaixo, e abrir um chamado na quality no setor TEF.
Para utilizar o tef da quality com adquirente cielo, certifique-se que o cliente não tenha um tef com adquirente cielo ativo, porque no momento que solicitar a carga full para cielo, o antigo tef vai parar de funcionar.
EXEMPLO DOS DADOS DO EMAIL
Dados do cliente
Razão social: Empresa Fulanos
Cnpj: 01.123.456/0001-78
Estado: ES
Número lógico: 41121489-3
Integradora: ( Sitef Software express)
Email: edson.fulano@hotmail.com.
Ao encaminhar o email para o suporte da quality, para enviar para cielo, se os dados estiverem todos corretos, irá receber esse retorno da cielo:
Recebendo esse email, solicite o setor da quality para dar uma carga no módulo da cielo na sitef.
OBSERVAÇÃO: Se no cliente, estiver funcionando um TEF (terceiros) com adquirente CIELO funcionando, no momento que solicitar a carga full para cielo, os cartões da cielo do outro tef vão parar de funcionar.
Então, é importante informar isso para os clientes e revendas.

### Como funciona «COMPROCARD» em «Adquirentes e Cartões»?

Associação de Combustível: Não
Multi-bandeira (Crédito / Débito): Não
Atualmente ele transaciona os cartões:
Dados e códigos Solicitados ( CÓDIGO ESTABELECIMENTO)
EXEMPLO
CÓDIGO ESTABELECIMENTO = 182742
Imagem abaixo como é inserido na sitef

### Como funciona «CTF FROTA ( Sem parar)» em «Adquirentes e Cartões»?

Associação de Combustível: Sim.
Multi-bandeira (Crédito / Débito): Não
Atualmente ele transaciona os cartões: Sem parar.
Dados e códigos Solicitados ( CÓDIGO ESTABELECIMENTO)
EXEMPLO
CÓDIGO ESTABELECIMENTO = 101554010437403

### Como funciona «FITCARD ( Neo, Prime, Link)» em «Adquirentes e Cartões»?

https://youtu.be/meELZIrHoTc
Associação de Combustível: Sim.
Multi-bandeira (Crédito / Débito): Não
Atualmente ele transaciona os cartões: Fitcard, Link frota, Neo, Prime combustível.
Dados e códigos solicitados ( CÓDIGO ESTABELECIMENTO)
EXEMPLO
CÓDIGO ESTABELECIMENTO = 1302184166
Imagem abaixo como é inserido na sitef
OBSERVAÇÃO: Poucas vezes, o código vem diferente, mas, maioria dos códigos de estabelecimento do módulo Fitcard começam com 130.

### O que é «Pix / TEF - Bancos e Dados para Configuração» e como funciona?

Abaixo, estão os bancos homologados na Sitef ( FEPAS) até o momento.
Atualizado: 01/02/2025
https://youtu.be/WOxricJ2AR8
Alguns bancos empregam diferentes tipos de dados e procedimentos específicos. Enquanto alguns requerem apenas a chave PIX, outros necessitam validar o CNPJ, alguns exigem o CLIENT ID e CLIENT SECRET, e há aqueles que demandam autorização no portal do banco. Após o preenchimento dos dados no sitef, é realizado um teste de validação do PSP. Nesse estágio, ocorre a comunicação entre o sitef e o banco para validar o PSP.
DADOS DOS BANCOS HOMOLOGADOS NA SITEF
Para auxiliar o cliente na solicitação dos dados bancários, fornecemos as seguintes informações:

### Como funciona «Itaú Unibanco S.A» em «Pix / TEF - Bancos e Dados para Configuração»?

Dados Solicitados
Observação: O cliente precisa liberar no portal do banco Itaú, quando selecionar o parceiros, precisa Encontrar ou escrever FISERV

### Como funciona «Sicoob S.A» em «Pix / TEF - Bancos e Dados para Configuração»?

Dados Solicitados
Observação: Para validar um CNPJ, é necessário solicitar os dados CLIENT ID e CLIENT SECRET.

### Como funciona «Sicredi» em «Pix / TEF - Bancos e Dados para Configuração»?

Dados Solicitados
OBS: O que precisa validar cnpj, pode solicitar os dados CLIENT ID e CLIENT SECRET

### O que é «TEF de Terceiros» e como funciona?

Esta página destina-se a fornecer informações sobre alguns TEF que possuem integração com o webPosto.
É necessário entrar em contato com o setor comercial para solicitar o contrato do TEF para terceiros.
O suporte da Quality está disponível para orientar sobre o local onde a configuração deve ser realizada, a fim de permitir que o TEF de terceiros se conecte ao WebPosto PDV.
A responsabilidade de fornecer as informações necessárias para preencher os campos de configuração no retaguarda, é da empresa responsável pelo TEF.
Até o momento, esses são os TEF que tem integração com o webPosto.
- SITEF
- CAPPTA
- AUTTAR
- PAYGO
- D-TEF
Na chave TEF-TIPO DE GERENCIADOR TEF, vai encontrar as gerenciadoras SITEF, CAPPTA, AUTTAR E PAYGO. a única que não vai aparecer é o DTEF, para aparecer, precisa inserir no banco local para aparecer no retaguarda.
Abaixo, está a select para inserir o DTEF no banco local para aparecer no retaguarda.
select * from configpista c where c.descricao like '%gerenciador%' and grupo = 'TEF'
Localize o PDV aonde estará o DTEF “ codpdv'
Valor_ configuracao e escreva DTEF integracaoweb e coloque N
E depois de salvar, feche o Retaguarda e abra, e selecione o pdv e na chave TEF-TIPO DE GERENCIADOR TEF, vai está aparecendo DTEF.
Na imagem abaixo, são apresentadas as chaves TEF no RETAGUARDA.
No RETAGUARDA, em CADASTRO> PDV>, e selecione o pdv que vai utilizar o TEF.
ABA CONFIGURAÇÃO DO PDV
Filtra ou pesquisa por “TEF” e utiliza a barra de rolagem para visualizar todas as chaves TEF.
Posteriormente, o técnico terceirizado preencherá os campos necessários com os dados em sua posse.
E em alguns tef de terceiros, a configuração é no PDV onde vai está o pinpad.

### O que é «Revenda / TEF» e como funciona?

Esta página foi criada especialmente para você, nosso parceiro, com o objetivo de facilitar a consulta e orientação na nossa base de conhecimento no setor TEF da Quality Automação. Utilize este espaço dedicado para acessar informações importantes e obter suporte de forma rápida e eficiente. Estamos aqui para ajudar você a alcançar o sucesso!

### Como funciona «SUPORTE SETOR TEF» em «Revenda / TEF»?

Voltar para o Índice
O suporte ao cliente da nossa empresa está aqui para ajudar você! O SETOR TEF, criou um processo simples e eficaz para você, de como iniciar o chat e encontrar informações necessárias acessando a nossa base de conhecimento CONFLUENCE CONTEÚDO TEF
A comunicação do TEF entre o computador e o pinpad depende de uma conexão estável e configurada corretamente. Para garantir um ótimo desempenho, é essencial que o computador esteja funcionando adequadamente, com sistema operacional atualizado e sem erros; que o pinpad esteja conectado corretamente e em bom estado; e que a rede de internet seja estável, sem interrupções. Além disso, é importante que o software do TEF esteja configurado e atualizado, evitando falhas de comunicação ou lentidão no processamento das transações.

### Como funciona «Nosso Suporte Técnico» em «Revenda / TEF»?

Nosso suporte técnico é moldado para atender cada chamado de forma personalizada, seja por ligação, chat ou acesso remoto. Caso o cliente não compreenda completamente no chat, realizamos uma ligação para garantir maior clareza. Importante ressaltar que não fornecemos suporte para equipamentos como pinpads, computadores, internet, sistemas operacionais ou TEF de terceiros. Trabalhamos com uma tolerância de 15 minutos aguardando a comunicação do cliente. Se não houver retorno nesse período, realizamos uma tentativa de contato por telefone. Caso ainda não obtenhamos resposta, o chamado será finalizado. Nosso compromisso é oferecer um atendimento eficiente e direcionado.
Iniciando o Chat no Setor TEF
Antes de abrir o chat: Por favor, verifique se o problema é temporário. Por exemplo, se algo apresentou falhas pela manhã e depois voltou ao normal. Além disso, explore nossa lista de exemplos de problemas e soluções. Muitas vezes, você pode encontrar a resposta rapidamente, sem precisar aguardar atendimento.
Ao iniciar o chat: Para agilizar o atendimento, siga estas orientações:
1. Informe seu nome, a empresa onde trabalha e o CNPJ do estabelecimento.
2. Explique a situação com clareza, indicando:
  - Se é uma instalação nova ou um sistema que já funcionava e parou.
  - Se o pinpad está ligado ou tela de modo de configuração
  - Se o problema ocorre em todos os terminais TEF ou apenas em alguns.
  - Se houve alguma alteração recente no PDV, como formatação, troca de máquina, queda de energia, entre outros.
  - Quando o problema começou e com qual frequência ocorre.
3. Sempre que possível, compartilhe detalhes adicionais, como fotos, vídeos e áudios. Esses materiais são essenciais para entendermos melhor o cenário.
Todo o material enviado será analisado com cuidado para garantir uma solução eficiente e rápida para o problema.

### Como funciona «Política de Conduta no Atendimento ao Suporte» em «Revenda / TEF»?

No atendimento ao suporte, não é tolerado nenhum tipo de desrespeito, seja por parte do cliente ou do atendente. Nosso objetivo é manter uma comunicação clara, respeitosa e profissional. Em situações de desrespeito, advertimos a parte envolvida e, se o comportamento inadequado persistir, o chamado poderá ser imediatamente finalizado. Ações que podem levar ao encerramento do atendimento incluem linguagem ofensiva, ameaças, recusa em colaborar ou seguir orientações, e qualquer outra conduta que comprometa o respeito mútuo e o andamento do suporte. Valorizamos a cordialidade como base para uma solução eficiente.
Solicitamos que sigam todas as instruções com atenção, mesmo que pareçam repetitivas ou extensas. Cada etapa é essencial para assegurar que o atendimento seja concluído com sucesso. Sua colaboração é fundamental para podermos ajudá-los da melhor maneira possível.
Agradecemos pela compreensão e confiança em nosso suporte!

### Como funciona «Solicitação de TEF da Quality» em «Revenda / TEF»?

Voltar para o Índice
OBSERVAÇÂO: É extremamente importante informar se o cliente utiliza algum sistema de TEF (Transferência Eletrônica de Fundos) de outra empresa no estabelecimento.
É essencial considerar esta informação para realizar qualquer tipo de integração no sistema do cliente.
Pontos a serem observados:
Compatibilidade: Verificar a compatibilidade entre nossos sistemas e o TEF da empresa utilizada pelo cliente.
Duplicação de cnpj: autorizando a duplicação do cnpj em nosso servidor sitef ( Prazo de até 2 dias úteis para a liberação).
Suporte Técnico: Quaisquer questões técnicas relacionadas ao TEF devem ser direcionadas ao suporte da empresa fornecedora do TEF.
Para solicitar o TEF da Quality Automação, por favor, enviem um e-mail para tef@webposto.com.br com a planilha preenchida corretamente e com todos os dados necessários.
A planilha deve conter as seguintes informações:
- Dados completos do cliente
- Informações das adquirentes
- Indicação de Multi-bandeiras
- Quantidade de terminais ( Pinpad - equivalente a quantidade de OTP)
Certifiquem-se de que todos os campos estejam preenchidos corretamente para agilizar o processamento da sua solicitação. Estamos à disposição para ajudar com qualquer dúvida.
Atenciosamente, Equipe Quality Automação

### Como Preencher a Planilha?

Imagem da planilha ( Solicite ao comercial da Quality)
Para obter esta planilha, você pode solicitá-la por e-mail para o setor comercial ou baixá-la clicando no botão ao lado. Clique Aqui
"Informamos que a obtenção de códigos lógicos, códigos de estabelecimentos e quaisquer dados necessários relacionados as adquirentes de cartões para utilização no sistema TEF é de total responsabilidade do cliente final. A empresa Quality é responsável apenas pelo cadastro dos dados fornecidos."
https://www.youtube.com/watch?v=_CltL35-fXk
Se alguma adquirente solicitar algumas informações sobre o tef da Quality, informe os dados abaixo.
Empresa: Quality Automação
Telefone: (27) 3062-5275
Email: suporte@webposto.com.br
Sistema: WebPosto
Integradora TEF: Sitef Software Express
Comunicação: Via VPN ( não tendo essa opção, informe Comunicação IP)

### Como funciona «Informações Sobre Virada de Sistema / TEF» em «Revenda / TEF»?

Voltar para o Índice
Gostaríamos de destacar alguns cuidados e precauções importantes a serem observados durante a transição de sistema TEF, a fim de garantir uma migração tranquila e bem-sucedida:
1. Verifique a Utilização de TEF
  - Confirme se o cliente utiliza um sistema de TEF. Caso afirmativo, verifique se ele continuará com o mesmo TEF após a migração. Além disso, confirme se o sistema de TEF utilizado é homologado pelo WEBPOSTO.
2. TEF de Terceiros
  - Caso o cliente mantenha um TEF de terceiros, é importante informar que a Quality não tem acesso aos dados de comunicação durante a instalação, nem oferece suporte após a implementação. Isso inclui atividades como carga de tabela, atualização de DLL, inclusão de número lógico no adquirente e visualização de vendas ou movimentos.
3. Mudança para o TEF da Quality ou adquirindo pela primeira vez
  - Se o cliente desejar mudar o sistema de TEF ou adquirir um novo, solicite todos os dados necessários com antecedência, preferencialmente algumas semanas antes da virada de sistema. Preencha a planilha correspondente e envie para o e-mail tef@webposto.com.br. Aguarde o retorno com o número da loja e OTP, confirmando que o cadastro do cliente foi criado no SiTef.
Esses cuidados são fundamentais para garantir uma transição eficiente e sem contratempos.
Abaixo, imagem do email das informações
Duplicação de CNPJ: Nesse caso, Ao realizar o cadastro na Sitef, há informação que este CNPJ pertence a carteira de outro integrador: Sendo assim, é necessário que o cliente nos envie um e-mail autorizando a duplicação do cnpj em nosso servidor sitef Segue texto de exemplo: ” Eu, "fulano de tal" responsável pelo cnpj "00.000.000/0000-00" autorizo a duplicação do cnpj pela empresa Quality Automação Ltda.”. OBS: autorizando a duplicação do cnpj em nosso servidor sitef ( Prazo de até 2 dias úteis para a liberação ).

### Como configurar «Revenda / TEF»?

Voltar para o Índice
A instalação completa do sistema TEF consiste em 3 etapas, configuração no portal da SITEF, configuração no retaguarda e a i nstalação no pdv onde vai ter o pinpad conectado.
Seguindo e configurando essas 3 etapas corretamente, o processo de configuração e instalação do sistema tef no WebPosto, será finalizado com sucesso.
1º - Configuração no portal da sitef ( Suporte da Quality que faz a configuração na Sitef)
Essa configuração é feita com base nos dados da planilha preenchida, com as informações corretas, vai ser preenchido os dados das adquirentes e cartões nos módulos na sitef.
Nas configurações no portal da sitef, não é feito nada relacionado a valores como desconto e ajuste de preço.
Todas as negociações de valores, contas, bancos e taxas, já são ajustadas entre cliente e adquirente.
Vídeo do 1º processo de configuração de conforme feito no portal da SITEF ( processo é feito pelo pessoal da Quality ou revendas que tiveram treinamento e possuem usuário no portal).
https://youtu.be/1aBBiGGVHkw
Cadastro do cliente criado na sitef
Cadastro do código de estabelecimento da adquirente no modulo informado
Se for liberado associação de produtos da adquirente solicitada.
Aplicar Carga de Tabelas no modulo solicitado
Verificar se aparece os bins dos cartões ( Os cartões) no visualizador de tabelas
Rotear o Multi-bandeiras para adquirentes solicitadas
Essa primeira etapa foi finalizada com sucesso. Foi feito a criação do cadastro, número lógico no modulo, carga de tabela e confirmado no visualizador de tabelas e roteamento do Multi-bandeiras.
Essas configurações no portal da sitef, são feitas pelo setor do TEF da Quality e também é disponível para Revendas, depois de um treinamento.
2º - Configuração no Retaguarda
Nessa etapa, é feita a configuração no retaguarda do Webposto, será preenchido alguns campos no configPDV no pdv que vai utilizar o pinpad.

