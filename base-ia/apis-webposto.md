# webPosto - APIs webPosto - Perguntas e Respostas


## APIs webPosto

### O que é «APIs webPosto» e como funciona?

- Utilizando API REST
- Obter Chave de Integração
- Documentação Swagger
- API´s Disponíveis
- Utilizando APIs para integrações específicas
- Webhooks de Integração
- API de Integração: Títulos a Pagar Unificados
- API de Integração: Produtos - Obrigatoriedade do CBS/IBS

### O que é «Utilizando API REST» e como funciona?

Veja antes:
Documentação Swagger - webPosto - Confluence (atlassian.net)
Obter Chave de Integração - webPosto - Confluence (atlassian.net)

### O que é «Utilizando API REST»?

API REST, também conhecida como API RESTful, é uma API (Interface de Programação de Aplicações) em conformidade com as restrições do estilo de arquitetura REST, permitindo a interação com serviços web RESTful. REST é a sigla em inglês para "Representational State Transfer", que em português significa "transferência de estado representacional".
API é um conjunto de definições e protocolos usado no desenvolvimento e na integração de aplicações. Às vezes, APIs são descritas como um contrato entre um provedor e um usuário de informações, estabelecendo o conteúdo exigido pelo consumidor (a chamada) e o conteúdo exigido pelo produtor (a resposta).
REST não é um protocolo ou padrão, mas sim um conjunto de restrições de arquitetura. Os desenvolvedores de API podem implementar a arquitetura REST de maneiras variadas.
Pense nas APIs como um mediador entre os usuários ou clientes e os recursos ou serviços web que eles querem obter. As APIs também servem para que organizações compartilhem recursos e informações e, ao mesmo tempo, mantenham a segurança, o controle e a obrigatoriedade de autenticação por permitirem determinar quem tem acesso e o que pode ser acessado

### Como funciona «Uma requisição consiste em» em «Utilizando API REST»?

- Um verbo ou método HTTP, que define que tipo de operação o servidor vai realizar;
- Um header, com o cabeçalho da requisição que passa informações sobre a requisição;
- Um path (caminho ou rota) para o servidor.
- Informação no corpo da requisição, sendo esta informação opcional.

### Como funciona «Métodos HTTP» em «Utilizando API REST»?

- O método GET (Consulta) é o método mais comum, geralmente é usado para solicitar que um servidor envie um recurso;
- O método POST (Cadastro) foi projetado para enviar dados de entrada para o servidor. Na prática, é frequentemente usado para suportar formulários HTML;
- O método PUT (Alteração) edita e atualiza todos os atuais dados do recurso de destino pelos dados passados na requisição;
- O método Patch (Alteração) aplica modificações parciais em um recurso. Logo, é possível modificar apenas uma parte do recurso. Diferente do método PUT.
- O método DELETE (Exclusão) que como o próprio nome já diz, deleta certo dado ou coleção do servidor.

### Como funciona «Código de retorno» em «Utilizando API REST»?

- 200 (OK), requisição atendida com sucesso;
- 201 (CREATED), objeto ou recurso criado com sucesso;
- 204 (NO CONTENT), objeto ou recurso deletado com sucesso. Também é retornado em alterações (PUT ou PATCH) que não devolvem conteúdo;
- 400 (BAD REQUEST), ocorreu algum erro na requisição (podem existir inumeras causas);
- 401 (UNAUTHORIZED), chave de integração não encontrada ou contrato da filial inativo. Mensagem: "Unidade de negócio não encontrada para a chave de Integração.";
- 403 (FORBIDDEN), a chave não tem permissão para a operação. Pode ocorrer quando a chave não está vinculada a um usuário ("Nenhum usuário configurado para uso."), quando o perfil do usuário vinculado não tem permissão para a rotina ("Usuario não tem permissão (...) para executar esta operação.") ou quando a rota não está liberada para a chave (retorno sem mensagem);
- 404 (NOT FOUND), rota ou coleção não encontrada;
- 412 (PRECONDITION FAILED), o recurso exige um contrato que a filial não possui. Exemplo: webhooks sem contrato ("Para utilizar webhooks, entre em contato com o comercial.");
- 429 (TOO MANY REQUESTS), o limite de requisições por minuto da chave foi excedido. Veja o tópico Limite de requisições abaixo;
- 500 (INTERNAL SERVER ERROR), ocorreu algum erro no servidor.
Principais mensagens do erro 400: "API-Key não informada." (chave não enviada), "Chave informada é inválida." (chave com tamanho diferente de 36 caracteres) e "GET com Body não permitido em produção." (consulta enviada com corpo).

### Como funciona «Limite de requisições» em «Utilizando API REST»?

- Cada chave de integração tem um limite de requisições por minuto, definido conforme o contrato. Para saber o limite de uma chave, consulte o suporte.
- Quando o limite é excedido, a API retorna o erro 429 com a mensagem "Limite de requisições alcançado. Tente novamente em N segundos." e o cabeçalho Retry-After, com o tempo de espera em segundos.
- A rota CONSUMO_CLIENTES tem limite próprio de 30 requisições por minuto.
- Para reduzir a quantidade de chamadas, use a paginação: o parâmetro limite define a quantidade de registros por página (máximo de 2000) e o parâmetro ultimoCodigo busca a página seguinte.

### Como funciona «Utilizando o Postman para obter dados dos Endpoints» em «Utilizando API REST»?

Link para download do Postman: https://www.postman.com/downloads/
Faça o download/instalação do programada postman. (Ao iniciar o programa ele solicita para criar login, é opcional esse login).
O Postman é uma ferramenta que dá suporte à documentação das requisições feitas pela API. Ele possui ambiente para a documentação, execução de testes de APIs e requisições em geral.
Todos os endpoint do webPosto, utilizam como parâmetro o campo CHAVE=sad54a64sda4s6d46a4s6d46a4sd. Como obter essa chave Obter Chave de Integração
A chave também pode ser enviada no cabeçalho HTTP X-API-Key, em vez do parâmetro na URL. A chave tem 36 caracteres. Não envie o cabeçalho Authorization nas chamadas feitas com a chave: se ele tiver um token vencido, a API retorna erro 401.

### Como funciona «Criando Request» em «Utilizando API REST»?

A criação das request serve para iniciar a integração com a API, utilizando os métodos ( GET, POST, PUT, PATCH, DELETE). Podem ser criadas de duas formas, 1 criando uma request avulsa, 2 importando a collection informada no final desse manual.

### Como funciona a integração «Obter Chave de Integração» com o webPosto?

Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de API Integração.
Para utilizar a API de Integração do webPosto, em qualquer integração por API ou no Power BI, será necessário obter a chave de Integração:
1. Acessar o WebPosto e navegar até Administração>Integrações>Integração depois clicar em [Incluir] no tipo de integração, API Integração, para gerar a Chave.
2. Após clicar em incluir, é obrigatório definir o Usuário do webPosto. O perfil desse usuário precisa ter permissão para as rotinas que serão consultadas ou alteradas pela API. Sem essa permissão, a API retorna erro 403.
3. Depois que a chave foi gerada, é necessário clicar em salvar.
4. Retornar a tela Administração>Integrações>Integração e copiar essa chave de Integração como na figura abaixo:
Incluir:
Copiar:
Definir Usuário:
Erros relacionados à chave:
- 401 "Unidade de negócio não encontrada para a chave de Integração.": a chave está incorreta ou o contrato da filial está inativo. Confira a chave copiada e, se estiver correta, solicite ao comercial a verificação do contrato.
- 403 "Nenhum usuário configurado para uso.": a chave não tem usuário vinculado. Defina o usuário conforme o passo 2.
- 403 "Usuario não tem permissão (Menu -> Rotina -> Função) para executar esta operação.": o perfil do usuário vinculado não tem permissão para a rotina indicada na mensagem. Libere a permissão para o perfil ou vincule a chave a outro usuário.
Segurança: a chave de integração tem 36 caracteres e dá acesso aos dados da filial. Não compartilhe a chave em conversas, e-mails ou prints. Ao pedir suporte, informe apenas a rota, os parâmetros e a mensagem de erro.
Para saber como enviar a chave nas requisições (parâmetro na URL ou cabeçalho X-API-Key), veja Utilizando API REST.

### O que é «Documentação Swagger» e como funciona?

https://web.qualityautomacao.com.br/webjars/swagger-ui/index.html?configUrl=/v3/api-docs/swagger-config#/Integra%C3%A7%C3%B5es
Os prints desta página são de uma versão anterior do Swagger. A tela atual pode ter pequenas diferenças, mas o caminho para encontrar a rota, o método e os parâmetros é o mesmo. As rotas atuais usam o formato com V1 (por exemplo, /INTEGRACAO/V1/ABASTECIMENTOS). As rotas no formato antigo, sem V1, continuam funcionando.

### Como saber qual é o método do endpoint?

No swagger já vem informando qual método o endpoint permite usar

### Como saber qual é o parâmetro que o endpoint precisa?

Agora sabemos que o endpoint INTEGRACAO/ABASTECIMENTO requer como obrigatório os parâmetros (dataInicial e dataFinal).
Os demais parâmetros (tipoData, ultimoCodigo, limite) são opcionais.
Todos os parâmetros devem ser escritos conforme estão no swagger.
Atualização: no formato atual, a rota de abastecimentos é /INTEGRACAO/V1/ABASTECIMENTOS (a rota /INTEGRACAO/ABASTECIMENTO continua funcionando). Os parâmetros obrigatórios continuam sendo dataInicial e dataFinal. Os parâmetros opcionais atuais são: tipoData, ultimoCodigo, limite (máximo de 2000 registros por chamada), dataHoraAtualizacao, afericao e empresaCodigo.

### O que é «API´s Disponíveis» e como funciona?

Atenção:
Para utilização do endpoint /INTEGRACAO/V1/FINANCEIROS_EXCLUSAO, precisa ser verificado se a configuração abaixo está ativa, para não gerar confusão na hora de analisar o retorno do endpoint.
Essa configuração gera 2 registros na exclusão (1- Documentos a Receber, 1- Movimento de conta).
Padrão das rotas: as rotas desta página seguem o formato atual, com /INTEGRACAO/V1/, o mesmo usado na documentação Swagger. As rotas no formato antigo, sem V1 (por exemplo, /INTEGRACAO/ABASTECIMENTO), continuam funcionando. Integrações que já usam o formato antigo não precisam ser alteradas.
Os campos de envio e de retorno de cada rota estão na Documentação Swagger.

### Como funciona «Integração Pedido Combustível» em «API´s Disponíveis»?

GET-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/CLIENTES
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PEDIDOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PEDIDOS/{id}
DELETE https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PEDIDOS/{id}
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PEDIDOS/{id}/DANFE
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PEDIDOS/{id}/FATURAR
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PEDIDOS/{id}/XML
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PEDIDOS/STATUS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PRODUTOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PEDIDOS/ENVIAR_PENDENTE/{unidade}
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PEDIDOS/{id}/RECEBER_TITULO_EM_CARTAO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/PEDIDO_COMBUSTIVEL/V1/PEDIDOS/{id}/XML_DIRETO

### Como funciona «Clientes» em «API´s Disponíveis»?

GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CLIENTES
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CLIENTES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CLIENTES_EMPRESA
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CLIENTES/{codigoCliente}/PRAZOS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CLIENTES_UNIDADE_NEGOCIO
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CLIENTES/{id}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CLIENTES_FROTA
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CLIENTES_FROTA_VEICULO/{clienteCodigo}
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CLIENTES_FROTA_VEICULO/{clienteCodigo}/{clienteVeiculoCodigo}

### Como funciona «Produtos» em «API´s Disponíveis»?

GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS_EMPRESA
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS_ESTOQUES
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS_INVENTARIOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS_LMC_LMP
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS_META
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS_COMISSAO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS_ESTOQUE_EXTRATO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS_ESTOQUE_PARADO

### Como funciona «Integrações» em «API´s Disponíveis»?

GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ABASTECIMENTOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ABASTECIMENTOS_ENCERRANTE
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ADIANTAMENTOS_FORNECEDORES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ADMINISTRADORAS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ALTERACOES_PRECO_COMBUSTIVEL
DELETE-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ARQUIVOS/{id}
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ARQUIVOS/{tipoOrigem}/{origem}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/AUDITORIA
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/BRINDES
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/BRINDES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CARTOES_COMPRA
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CARTOES_EDI_ARQUIVO_WEBPOSTO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CARTOES_PAGAR
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CARTOES_REMESSA
PATCH-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CARTOES/{id}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CHEQUES_PAGAR
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/DRES
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/DUPLICATAS/{duplicataCodigo}/RECEBER
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ENVIOS_EMAIL
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ENVIOS_WHATSAPP
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ESTOQUES
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/FORNECEDORES
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/FORNECEDORES_UNIDADE_NEGOCIO
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/IMENDES/CORRIGIR_PRODUTOS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/LANCAMENTOS_CONTABEIS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/MOVIMENTACOES_CAIXA
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/MOVIMENTOS_CONTA
PATCH-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/MOVIMENTOS_CONTA
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NOTAS_ENTRADA/XML/{chaveNfe}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NOTAS_MANIFESTACAO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NOTAS_SERVICOS/ITENS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/OFXS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PDVS_CONFIGURACAO
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PEDIDOS_COMPRAS
DELETE-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRAZO_TABELA_PRECOS_ITENS/{id}
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRAZO_TABELA_PRECOS/{id}/ITENS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PREMIACOES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PREMIACOES_CLIENTES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PREMIACOES/MOVIMENTOS
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRODUTOS/{id}
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/AUTORIZA_PAGAMENTO_ABASTECIMENTOS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/AUTORIZAR_NFES_SAIDA/{notaCodigo}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/BICOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/BOMBAS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CAIXAS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CAIXAS_APRESENTADO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CARTOES
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CARTOES
DELETE-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CARTOES/{id}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CENTROS_CUSTO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CHEQUES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/CNPJ_REDES_PAGPIX
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NOTAS_ENTRADA
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NOTAS_ENTRADA/ITENS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CARTOES_CLUBGAS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/DESPESAS_FINANCEIRO_REDE
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/FUNCIONARIOS_IDENTFID
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRECOS_IDENTIFID
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/RECEBER_CARTOES
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/RECEBER_TITULOS_CONVERTIDOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/RELATORIOS_PERSONALIZADOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/SANGRIAS_CAIXA
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/SUB_GRUPOS_REDE
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/CONSULTAR_VIEW
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CONSUMO_CLIENTES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CONTAS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/CONTAGEM_ESTOQUES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/DFE_XMLS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/DFE_XMLS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/DUPLICATAS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/EMPRESAS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ESTOQUES_PERIODO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/FINANCEIROS_EXCLUSAO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/FORMAS_PAGAMENTO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/FORMAS_PAGAMENTO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/FORNECEDORES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/FUNCIONARIOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/FUNCIONARIOS_META
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/FUNCOES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/GRUPOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/GRUPOS_CLIENTE
POST->https://web.qualityautomacao.com.br/INTEGRACAO/V1/GRUPOS_CLIENTE
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/GRUPOS_CLIENTE/{id}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/GRUPOS_META
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/ICMS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/LANCAMENTOS_CONTABEIS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/MAPAS_DESEMPENHO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/MOVIMENTOS_CONTA
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NFCES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NFCES/{id}/XMLS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NOTAS_SAIDA
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NOTAS_SAIDA/XMLS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NOTAS_SAIDA_ITENS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/NOTAS_SERVICO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PDVS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PEDIDO_COMBUSTIVEL/CLIENTES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PEDIDOS_TRR
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PIS_COFINS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PLACARES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PLANOS_CONTA_CONTABIL
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PLANOS_CONTA_GERENCIAL
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/PRAZOS
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/REAJUSTAR_ESTOQUES_PRODUTOS_COMBUSTIVEL
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/REAJUSTAR_PRODUTOS
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/RECEBER_CHEQUES
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/RECEBER_TITULOS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/REVENDEDORES_ANP
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/SATS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TABELA_PRECOS_PRAZO
PATCH-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TABELA_PRECOS_PRAZO/{id}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TANQUE_ENTRADA
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TANQUE_MEDIDA
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TANQUE_MEDIDA
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TANQUES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TITULOS_PAGAR
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TITULOS_PAGAR
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TITULOS_PAGAR_UNIFICADOS
DELETE-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TITULOS_PAGAR/{id}
PATCH-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TITULOS_PAGAR/PAGAR
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TITULOS_RECEBER
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TITULOS_RECEBER
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TRANSFERENCIAS_BANCARIAS
DELETE-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TRANSFERENCIAS_BANCARIAS/{id}
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TROCA_PRECOS_COMBUSTIVEIS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TROCA_PRECOS_PRODUTOS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/TROCAR_PRECOS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VALES_CLIENTE
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VALES_CLIENTES
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VALES_FUNCIONARIO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VENDA_CLIENTE
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VENDA_PRODUTO
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VERIFICAR_LANCAMENTO_CONTABIL_EXCLUIDO
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V2/PEDIDOS_COMPRAS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V2/PRODUTOS_ESTOQUE_EXTRATO
PATCH-> https://web.qualityautomacao.com.br/INTEGRACAO/V2/TITULOS_PAGAR/{id}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V2/TRANSFERENCIAS_BANCARIAS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V2/VENDAS/{idList}

### Como funciona «Venda» em «API´s Disponíveis»?

GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VENDAS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VENDAS_FORMA_PAGAMENTO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VENDAS/ITENS
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VENDAS/{idList}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VENDAS/ITENS/FIDELIDADE
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/VENDAS_RESUMO

### Como funciona «Webhooks» em «API´s Disponíveis»?

Cadastro das URLs que recebem avisos automáticos do webPosto. Para usar webhooks, a filial precisa ter o contrato de webhook liberado pelo comercial.
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/WEBHOOKS
POST-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/WEBHOOKS
PUT-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/WEBHOOKS/{id}
DELETE-> https://web.qualityautomacao.com.br/INTEGRACAO/V1/WEBHOOKS/{id}

### Como funciona «Relatórios» em «API´s Disponíveis»?

GET-> https://web.qualityautomacao.com.br/INTEGRACAO/RELATORIO/MAPA_DESEMPENHO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/RELATORIO/PRODUTIVIDADE_FUNCIONARIO
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/RELATORIO/RELATORIO_PERSONALIZADO/{relatorioCodigo}
GET-> https://web.qualityautomacao.com.br/INTEGRACAO/RELATORIO/VENDA_PERIODO

### O que é «Utilizando APIs para integrações específicas» e como funciona?

Essa integração serve para a EDI Equals consumir somente os endpoints (/INTEGRACAO/CARTAOe /INTEGRACAO/EMPRESAS). Ou seja, o token de acesso é restrito somente para os dois endpoints mencionado.
- Com o endpoint de CARTAO a Equals consegue visualizar todos os cartões que o posto possui em (webPosto > Financeiro > Cartão), somente para visualização.
- Com o endpoint de EMPRESAS a Equals consegue visualizar todos os dados cadastrais das filiais da rede (webPosto > Administração > Filial), somente para visualização.
1º Liberação de contrato com o setor comercial da Quality:
Contrato a ser liberado: API - Integração - Equals
(Cliente ou a revenda precisa entrar em contato com o setor comercial para liberação: carla.colodete@qualityautomacao.com)
Exemplo de um contrato criado no site dos parceiros:
2º Criação do token:
Após o setor comercial da Quality liberar o contrato, será necessário gerar o token de acesso.
- Para criar o token de acesso, precisa entrar em (webPosto > Administração > Integrações > aba Integração - procurar a integração API - Integração - Equals).
- Depois, precisa clicar em Incluir para gerar o token.
- Com o token gerado na tela, basta clicar em Salvar.(Conforme imagem)
Após o token gerado, o cliente precisa informar a Equals esse código:
- Após salvar o token, basta entrar novamente na tela (webPosto > Administração > Integrações > aba Integração - procurar a integração API - Integração - Equals).
- Clicar no botão Copiar para copiar a chave( token ) gerado, conforme imagem.
- Depois é só enviar essa chave para Equals via (E-mail, whatsapp ou qualquer outro meio de contato)

### Como funciona «Api Integracao - Geral» em «Utilizando APIs para integrações específicas»?

Essa integração libera o consumo para todos os endpoints da Quality Automação.
1º Liberação de contrato com o setor comercial da Quality:
Contrato a ser liberado: API Integração
(Cliente ou a revenda precisa entrar em contato com o setor comercial para liberação: carla.colodete@qualityautomacao.com)
Exemplo de um contrato criado no site dos parceiros:
2º Criação do token:
Após o setor comercial da Quality liberar o contrato, será necessário gerar o token de acesso.
- Para criar o token de acesso, precisa entrar em (webPosto > Administração > Integrações > aba Integração - procurar a integração Api Integração.
- Depois, precisa clicar em Incluir para gerar o token.
- Com o token gerado na tela, basta clicar em Salvar.(Conforme imagem)
Após o token gerado, pode ser usado para (Integrações com sistemas, sistemas de BI, entre outros)
- Após salvar o token, basta entrar novamente na tela (webPosto > Administração > Integrações > aba Integração - procurar a integração Api Integração).
- Clicar no botão Copiar para copiar a chave( token ) gerado, conforme imagem.
- Depois é só utilizar no sistema desejado.

### Como funciona «API Integração - GAIA» em «Utilizando APIs para integrações específicas»?

Essa integração libera o consumo para os endpoints:
/INTEGRACAO/EMPRESAS
/INTEGRACAO/GRUPO
/INTEGRACAO/PRODUTO
/INTEGRACAO/PRODUTO_ESTOQUE
/INTEGRACAO/PRODUTO_INVENTARIO
Os endpoints liberados servem para integração com um sistema de contagem de estoque, onde o parceiro consulta os dados de estoque e retorna para o webPosto a contagem de cada produto.
1º Liberação de contrato com o setor comercial da Quality:
Contrato a ser liberado: API - Integração - GAIA
(Cliente ou a revenda precisa entrar em contato com o setor comercial para liberação: carla.colodete@qualityautomacao.com)
Exemplo de um contrato criado no site dos parceiros:
2º Criação do token:
Após o setor comercial da Quality liberar o contrato, será necessário gerar o token de acesso.
- Para criar o token de acesso, precisa entrar em (webPosto > Administração > Integrações > aba Integração - procurar a integração API - Integração - GAIA.
- Depois, precisa clicar em Incluir para gerar o token.
- Com o token gerado na tela, basta clicar em Salvar.(Conforme imagem)
Após o token gerado, pode ser usado para (Integrações com sistemas que precisam fazer contagem de estoque)
- Após salvar o token, basta entrar novamente na tela (webPosto > Administração > Integrações > aba Integração - procurar a integração API - Integração - GAIA).
- Clicar no botão Copiar para copiar a chave( token ) gerado, conforme imagem.
- Depois é só utilizar no sistema desejado.

### Como funciona «API Integração - Gesplan» em «Utilizando APIs para integrações específicas»?

Essa integração é utilizada em conjunto com API Integração. Com esse contrato ativo, todo registro do financeiro que é excluído no webPosto é armazenado em uma tabela do banco de dados e disponibilizado no endpoint /INTEGRACAO/FINANCEIRO_EXCLUSAO.
Precisa ter o contrato Api - Integração liberado.
Para fins de histórico de exclusão do modulo financeiro do webPosto.
1º Liberação de contrato com o setor comercial da Quality:
Contrato a ser liberado: API - Integração - Gesplan
(Cliente ou a revenda precisa entrar em contato com o setor comercial para liberação: carla.colodete@qualityautomacao.com)
Exemplo de um contrato criado no site dos parceiros:
2º Criação do token:
Após o setor comercial da Quality liberar o contrato, será necessário gerar o token de acesso.
- Para criar o token de acesso, precisa entrar em (webPosto > Administração > Integrações > aba Integração - procurar a integração API - Integração - Gesplan.
- Depois, precisa clicar em Incluir para gerar o token.
- Com o token gerado na tela, basta clicar em Salvar.(Conforme imagem)
Após o token gerado, pode ser usado para (Integrações com sistemas ou sistemas de analise de dados).
- Após salvar o token, basta entrar novamente na tela (webPosto > Administração > Integrações > aba Integração - procurar a integração API - Integração - Gesplan).
- Clicar no botão Copiar para copiar a chave( token ) gerado, conforme imagem.
- Depois é só utilizar no sistema desejado.
Utilização no programa Postman:

### Como funciona a integração «Webhooks de Integração» com o webPosto?

Como consultar, cadastrar, alterar e excluir webhooks pela API de Integração do webPosto. Os exemplos usam valores fictícios.
Pré-requisito: para usar webhooks, a filial precisa ter o contrato de webhook liberado pelo setor comercial. Sem esse contrato, qualquer chamada a /INTEGRACAO/V1/WEBHOOKS retorna 412 com a mensagem "Para utilizar webhooks, entre em contato com o comercial."
Contratos de webhook disponíveis, com o código do tipo de serviço correspondente:
- 116: Webhook - Títulos a pagar
- 117: Webhook - Títulos a receber
- 631: Webhook - Vendas
- 926: Webhook - Value Rodoil

### O que é «Webhooks de Integração»?

As rotas /INTEGRACAO/V1/WEBHOOKS permitem gerenciar os webhooks da filial: listar os existentes, cadastrar, alterar e excluir.
- GET: Rota: /INTEGRACAO/V1/WEBHOOKS; Ação: Lista os webhooks configurados para a filial; Resposta de sucesso: 200, lista de webhooks
- POST: Rota: /INTEGRACAO/V1/WEBHOOKS; Ação: Cadastra um novo webhook para a filial; Resposta de sucesso: 200, código (id) do webhook criado
- PUT: Rota: /INTEGRACAO/V1/WEBHOOKS/{id}; Ação: Altera um webhook da filial; Resposta de sucesso: 204, sem conteúdo
- DELETE: Rota: /INTEGRACAO/V1/WEBHOOKS/{id}; Ação: Exclui um webhook da filial; Resposta de sucesso: 204, sem conteúdo
Não existe rota para consultar um único webhook pelo código. Para ver um webhook específico, use a listagem (GET) e localize o id desejado.

### Como funciona «Autenticação e formato» em «Webhooks de Integração»?

- As chamadas usam a mesma chave de integração das demais rotas /INTEGRACAO, enviada no parâmetro chave da URL ou no cabeçalho X-API-Key. Veja Obter Chave de Integração e Utilizando API REST.
- O corpo das requisições e das respostas é JSON (Content-Type: application/json).
- A rota antiga /INTEGRACAO/WEBHOOK, sem V1, continua funcionando.

### Como funciona «Tipos de evento» em «Webhooks de Integração»?

O campo tipo define qual informação o webhook envia. Valores aceitos:
- VENDA: Venda
- PRODUTO_UNIDADE_NEGOCIO: Produto
- TITULO_PAGAR: Título a pagar
- NOTA_DUPLICATA: Duplicata
- LANCAMENTO_CONTABIL: Lançamento contábil

### Como funciona «Listar webhooks» em «Webhooks de Integração»?

GET /INTEGRACAO/V1/WEBHOOKS
Não recebe parâmetros além da chave. Retorna uma lista com os webhooks configurados.
- id: Tipo: inteiro; Descrição: Código do webhook
- tipo: Tipo: texto; Descrição: Tipo de evento (ver item 2)
- descricaoTipo: Tipo: texto; Descrição: Descrição do tipo de evento
- ativo: Tipo: booleano; Descrição: Se o webhook está ativo
- descricao: Tipo: texto; Descrição: Nome para identificar o webhook
- urlDestino: Tipo: texto; Descrição: URL que recebe os dados
- tipoAutenticacao: Tipo: texto ou null; Descrição: Tipo de autenticação exigido pela URL de destino
- parametros: Tipo: objeto; Descrição: Parâmetros adicionais do webhook
O token de autenticação (tokenAutenticacao) não é devolvido na listagem.
GET https://web.qualityautomacao.com.br/INTEGRACAO/V1/WEBHOOKS X-API-Key: SUA_CHAVE Resposta 200: [ { "id": 2048, "tipo": "VENDA", "descricaoTipo": "Venda", "ativo": true, "descricao": "Webhook de vendas", "urlDestino": "https://meusistema.exemplo.com/webhook/vendas", "tipoAutenticacao": "Bearer", "parametros": {} } ]

### Como funciona «Cadastrar webhook» em «Webhooks de Integração»?

POST /INTEGRACAO/V1/WEBHOOKS
- tipo: Tipo: texto; Obrigatório: Sim; Regras: Um dos valores do item 2
- ativo: Tipo: booleano; Obrigatório: Não; Regras: Padrão true. Com false, o webhook fica cadastrado sem enviar dados
- descricao: Tipo: texto; Obrigatório: Sim; Regras: Não pode ser vazio. Até 100 caracteres
- urlDestino: Tipo: texto; Obrigatório: Sim; Regras: Não pode ser vazio. Deve ser uma URL válida. Até 300 caracteres
- tipoAutenticacao: Tipo: texto; Obrigatório: Não; Regras: Até 100 caracteres (exemplo: Bearer). Pode ser null quando a URL não exige autenticação
- tokenAutenticacao: Tipo: texto; Obrigatório: Não; Regras: Até 500 caracteres. Pode ser null
- parametros: Tipo: objeto; Obrigatório: Não; Regras: Parâmetros adicionais. Envie {} quando não houver
Resposta: 200, com o código do webhook criado: { "id": número }.
Regra de duplicidade: não é possível ter dois webhooks do mesmo tipo com a mesma urlDestino no contrato da filial. A tentativa retorna 400 com a mensagem "Já existe um webhook do tipo Venda com esta URL para o contrato." (a mensagem mostra a descrição do tipo).
POST https://web.qualityautomacao.com.br/INTEGRACAO/V1/WEBHOOKS X-API-Key: SUA_CHAVE Content-Type: application/json { "tipo": "VENDA", "ativo": true, "descricao": "Webhook de vendas", "urlDestino": "https://meusistema.exemplo.com/webhook/vendas", "tipoAutenticacao": "Bearer", "tokenAutenticacao": "TOKEN_DO_SEU_SISTEMA", "parametros": {} } Resposta 200: { "id": 2048 }

### Como funciona «Alterar webhook» em «Webhooks de Integração»?

PUT /INTEGRACAO/V1/WEBHOOKS/{id}
Altera o webhook do id informado na URL. O corpo é igual ao do cadastro, sem o campo tipo: o tipo de evento não pode ser alterado. Para trocar o tipo, exclua o webhook e cadastre outro.
- ativo: Tipo: booleano; Obrigatório: Não; Regras: Com false, pausa o envio sem apagar o cadastro
- descricao: Tipo: texto; Obrigatório: Sim; Regras: Não pode ser vazio. Até 100 caracteres
- urlDestino: Tipo: texto; Obrigatório: Sim; Regras: Não pode ser vazio. Deve ser uma URL válida. Até 300 caracteres
- tipoAutenticacao: Tipo: texto; Obrigatório: Não; Regras: Até 100 caracteres
- tokenAutenticacao: Tipo: texto; Obrigatório: Não; Regras: Até 500 caracteres
- parametros: Tipo: objeto; Obrigatório: Não; Regras: Parâmetros adicionais
Os campos opcionais que não forem enviados, ou forem enviados como null, mantêm o valor atual. Os campos descricao e urlDestino devem ser sempre enviados.
Resposta: 204, sem conteúdo. Se o id não existir ou não pertencer ao contrato da filial, retorna 404 com a mensagem "Webhook não encontrado.". A regra de duplicidade do cadastro também vale na alteração.
PUT https://web.qualityautomacao.com.br/INTEGRACAO/V1/WEBHOOKS/2048 X-API-Key: SUA_CHAVE Content-Type: application/json { "ativo": false, "descricao": "Webhook de vendas (pausado)", "urlDestino": "https://meusistema.exemplo.com/webhook/vendas" } Resposta 204 (sem conteúdo)

### Como funciona «Excluir webhook» em «Webhooks de Integração»?

DELETE /INTEGRACAO/V1/WEBHOOKS/{id}
Exclui o webhook do id informado. Não tem corpo. Resposta: 204, sem conteúdo. Se o id não existir ou não pertencer ao contrato da filial, retorna 404 com a mensagem "Webhook não encontrado.".
Para apenas interromper o envio por um tempo, prefira alterar o webhook com "ativo": false.

### Como funciona a integração «API de Integração: Títulos a Pagar Unificados» com o webPosto?

Objetivo: o endpoint GET /INTEGRACAO/V1/TITULOS_PAGAR_UNIFICADOS retorna os títulos a pagar originais que foram unificados (mesclados) em um único título no webPosto. Assim, o sistema externo enxerga cada título que compôs a unificação, com número, descrição, datas, valor e parcela de origem.
Quando utilizar: quando um sistema integrado (ERP, conciliação, BI) consulta os títulos a pagar pela API /INTEGRACAO/V1/TITULOS_PAGAR e encontra um título resultante de unificação. O endpoint TITULOS_PAGAR retorna somente o título agrupador, com o valor total; para saber quais títulos o compõem, o integrador consulta este novo endpoint.

### Quais são os benefícios de «API de Integração: Títulos a Pagar Unificados»?

- Rastreabilidade dos títulos que compuseram uma unificação, sem perder o detalhe de cada documento.
- Conciliação financeira e auditoria dos dados integrados com o valor de cada título original.
- Consulta por período (movimento ou vencimento) ou diretamente pelo código do título.

### Quais são os pré-requisitos de «API de Integração: Títulos a Pagar Unificados»?

- Chave de integração ativa, cadastrada no webPosto em Configurações > Parâmetros > Integrações.
- O usuário vinculado à chave de integração precisa ter a permissão Inserir na tela Título a pagar (menu Financeiro), no perfil de permissões do usuário.
- A chave de integração precisa estar vinculada às filiais cujos títulos serão consultados: o endpoint retorna apenas títulos dessas filiais.
- Existência de títulos a pagar unificados no período ou no código consultado.

### Como acessar «API de Integração: Títulos a Pagar Unificados»?

Menu no sistema (configuração da chave): Configurações > Parâmetros > Integrações
Link de acesso (endpoint): https://web.qualityautomacao.com.br/INTEGRACAO/V1/TITULOS_PAGAR_UNIFICADOS
Método HTTP: GET
Perfil necessário: usuário vinculado à chave de integração com a permissão Inserir na tela Título a pagar (Financeiro).
Observação: a chave de integração (parâmetro chave) é obrigatória em todas as requisições. Se o usuário vinculado à chave não tiver a permissão, a requisição é recusada.

### Qual é o resumo rápido para usar «API de Integração: Títulos a Pagar Unificados»?

Fluxo resumido:
[Gerar/obter a chave de integração] > [Consultar /INTEGRACAO/V1/TITULOS_PAGAR] > [Identificar o título unificado] > [Consultar TITULOS_PAGAR_UNIFICADOS pelo código ou por período] > [Ler a lista resultados]
- Etapa: Ação; Resultado esperado
- 1: Obter a chave de integração em Configurações > Parâmetros > Integrações.; Chave disponível e usuário vinculado com a permissão Inserir em Título a pagar.
- 2: Consultar os títulos pela API /INTEGRACAO/V1/TITULOS_PAGAR.; Lista dos títulos a pagar; o título unificado aparece com o valor total.
- 3: Chamar TITULOS_PAGAR_UNIFICADOS informando tituloPagarOrigemCodigo (código do título unificado) ou o período (dataInicial e dataFinal).; HTTP 200 com os títulos originais que compõem a unificação.
- 4: Se o retorno tiver o limite de registros, repetir a chamada com ultimoCodigo.; Próxima página de resultados, até a lista voltar vazia.

### Quais permissões são necessárias para «API de Integração: Títulos a Pagar Unificados»?

1. No webPosto, acesse Configurações > Parâmetros > Integrações e identifique a chave de integração usada pelo sistema externo.
2. Verifique qual usuário está vinculado a essa chave.
3. No perfil de permissões desse usuário, no menu Financeiro, tela Título a pagar, marque a operação Inserir.
4. Salve as permissões.

### Como funciona «Consultar os títulos unificados por período» em «API de Integração: Títulos a Pagar Unificados»?

1. Monte a requisição GET com chave, dataInicial e dataFinal (formato AAAA-MM-DD).
2. Opcionalmente, informe dataFiltro = MOVIMENTO (padrão) ou VENCIMENTO para escolher a data usada no período.
3. Envie a requisição. O retorno traz ultimoCodigo e a lista resultados com os títulos originais.
4. Se a lista vier com 200 registros (limite padrão), repita a chamada informando ultimoCodigo com o valor recebido, até a lista voltar vazia.

### Como funciona «Consultar pelo código do título» em «API de Integração: Títulos a Pagar Unificados»?

1. Para listar todos os títulos que compõem uma unificação, informe tituloPagarOrigemCodigo com o código do título unificado (o código retornado pela API TITULOS_PAGAR).
2. Para buscar um único título original, informe tituloPagarCodigo.
3. Quando um código é informado, as datas não são obrigatórias e, se enviadas, são ignoradas.video_1280.mp4

### Como funciona a integração «API de Integração: Produtos - Obrigatoriedade do CBS/IBS» com o webPosto?

Objetivo: orientar o envio dos dados de CBS/IBS na inclusão e na alteração de produtos pela API de Integração. Nos endpoints POST e PUT /INTEGRACAO/V1/PRODUTOS, o bloco tributoCbsIbs e todos os seus campos são obrigatórios.
Quando utilizar: ao integrar um sistema externo que inclui ou altera produtos no webPosto, ou ao receber da API uma mensagem de erro sobre os campos de CBS/IBS.

### Quais são os benefícios de «API de Integração: Produtos - Obrigatoriedade do CBS/IBS»?

- Os produtos incluídos ou alterados pela integração já ficam com a tributação de CBS/IBS preenchida.
- A API recusa dados ausentes ou diferentes da classificação tributária cadastrada, antes de gravar o produto.
- As mensagens de retorno indicam qual campo precisa ser corrigido.

### Quais são os pré-requisitos de «API de Integração: Produtos - Obrigatoriedade do CBS/IBS»?

- Contrato da API de Integração ativo e chave de integração gerada no webPosto.
- CST e classificação tributária de CBS/IBS cadastrados na rede, em Fiscal > Configurações > CBS/IBS.
- Grupo de produto e demais cadastros usados na requisição já existentes no webPosto.
- Versão mínima: 26.12.1.4.

### Como acessar «API de Integração: Produtos - Obrigatoriedade do CBS/IBS»?

Menu no sistema: Administração > Integrações > Integração (geração da chave)
Link de acesso: Swagger da API de Integração
Perfil necessário: chave de integração vinculada a um usuário com permissão de inclusão, para o POST, e de alteração, para o PUT.
Observação: o uso da API depende da contratação da API de Integração, tratada com o setor comercial da Quality antes da geração da chave. A obrigatoriedade do CBS/IBS não depende de liberação interna.

### Qual é o resumo rápido para usar «API de Integração: Produtos - Obrigatoriedade do CBS/IBS»?

Fluxo resumido:
[Conferir a classificação no webPosto] > [Montar o bloco tributoCbsIbs] > [Enviar POST ou PUT] > [Conferir o retorno]
- 1: Ação: Consultar o CST, a classificação tributária e os percentuais em Fiscal > Configurações > CBS/IBS.; Resultado esperado: Valores a enviar na requisição identificados.
- 2: Ação: Preencher os 6 campos do bloco tributoCbsIbs.; Resultado esperado: Bloco completo, com os mesmos valores do cadastro.
- 3: Ação: Enviar POST /INTEGRACAO/V1/PRODUTOS para incluir.; Resultado esperado: Retorno 201 com o código do produto.
- 4: Ação: Enviar PUT /INTEGRACAO/V1/PRODUTOS/{id} para alterar.; Resultado esperado: Retorno 204, sem conteúdo.
- 5: Ação: Se o retorno for 400, 404 ou 412, corrigir o campo indicado e reenviar.; Resultado esperado: Produto gravado com a tributação de CBS/IBS.

### Como funciona «Montar o bloco de CBS/IBS» em «API de Integração: Produtos - Obrigatoriedade do CBS/IBS»?

1. Acesse Fiscal > Configurações > CBS/IBS e localize a classificação tributária do produto.
2. Anote o CST, a classificação tributária e os percentuais cadastrados.
3. Inclua no corpo da requisição o bloco tributoCbsIbs, com os 6 campos preenchidos. Quando não houver redução, envie 0.
4. Para conferir a tributação de um produto já cadastrado, acesse Cadastros > Produtos, abra o produto e consulte Tributos > CBS/IBS. A tela mostra a alíquota efetiva. Na requisição, envie a alíquota e a redução cadastradas na classificação.
"tributoCbsIbs": { "cst": "000", "classificacaoTributaria": "000001", "percentualCbs": 0.9, "percentualReducaoCbs": 0, "percentualIbs": 0.1, "percentualReducaoIbs": 0 }
Print da tela:

### Como funciona «Incluir um produto (POST)» em «API de Integração: Produtos - Obrigatoriedade do CBS/IBS»?

1. Envie a requisição para POST /INTEGRACAO/V1/PRODUTOS, com a chave de integração, os dados do produto e o bloco tributoCbsIbs.
2. Confira o retorno 201 Created, com o código gerado em codProduto.
3. Guarde o codProduto: ele é usado na alteração do produto.
4. Confira o produto em Cadastros > Produtos. A coluna Ref. mostra a referência do produto, que é diferente do codProduto.
Print da tela:

### Como funciona «Alterar um produto (PUT)» em «API de Integração: Produtos - Obrigatoriedade do CBS/IBS»?

1. Envie a requisição para PUT /INTEGRACAO/V1/PRODUTOS/{id}, com o código do produto no lugar de {id}.
2. Envie também o bloco tributoCbsIbs completo, mesmo que a alteração seja só de descrição ou de preço.
3. Confira o retorno 204 No Content.
4. Confira os novos dados do produto em Cadastros > Produtos.
Print da tela:

