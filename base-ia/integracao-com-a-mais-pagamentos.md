# webPosto - Integração com a Mais Pagamentos - Perguntas e Respostas


## Integração com a Mais Pagamentos

### Como funciona a integração «Integração com a Mais Pagamentos» com o webPosto?

- Mais Pagamentos
- PIX Integrado
- Operações PIX
- PIX Cobrança
- PIX SaqPay

### Como funciona a integração «Mais Pagamentos» com o webPosto?

A Mais Pagamentos é uma empresa de tecnologia financeira (fintech), por meio de suas integrações e APIs, a Mais Pagamentos possibilita que empresas realizem e acompanhem transações de forma automatizada, facilitando processos como recebimento, conciliação e gestão dos pagamentos.

### Como funciona «Aplicativo» em «Mais Pagamentos»?

A Mais Pagamentos tem algum aplicativo? Quais informações ele oferece? Como tenho acesso?
O aplicativo PagPixStore está disponível somente para visualização das 10 últimas transações e cobranças.
Para registrar:
No Portal Mais Pagamentos: Vai na *aba Contas* / Clicar no *QrCode* / Vai gerar o QrCode na tela.
No Aplicativo: Na página inicial do APP / Clicar no QrCode / Vai abrir a câmera / Apontar para o QrCode da tela do computador.

### Como funciona «Relação de Bancos e Adquirentes Homologados para Transacionar PIX via Mais Pagamentos» em «Mais Pagamentos»?

- Banco do Brasil
- Cielo
- Itaú
- Getnet
- Sicredi
- Saqpay
- Santander

### Como funciona a integração «PIX Integrado» com o webPosto?

Atenção!
Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.

### Como funciona «Copiar ID Conta» em «PIX Integrado»?

Após o contato com o setor comercial e com a conta aberta, acesse o site para copiar o ID Conta para ser utilizado no cadastro de conta no webPosto.
Solicite ao suporte mais pagametos o ID da conta.

### Como funciona «Cadastro de Conta» em «PIX Integrado»?

Para vincular o webPosto à conta da Mais Pagamentos, cole o ID Conta copiado em ID Mais Pagamentos em Cadastro > Movimento > Contas.Marque os campos Conta Bancária, Recebe Transferência e Ativo, essenciais para a integração.

### Como funciona «Chave PIX» em «PIX Integrado»?

Solicite ao setor comercial do Mais Pagamentos a chave PIX para vincular ao PDV.
A chave Pix fica disponível no portal Mais Pagamentos, ao qual somente o Mais Pagamentos tem acesso.

### Como configurar «PIX Integrado»?

Vincular a chave PIX e o ID Conta aos PDV’s que irão utilizar o PIX integrado, com o Grupo PIX filtrado, colar a ID Conta em [PIX-Conta] e chave PIX em [PIX-Chave] em Cadastro > Setores > PDV > Seleciona o PDV > Configurações > Filtra o grupo PIX.Também é possível configurar o valor mínimo da transação PIX na chave
[PIX-Valor Mínimo].

### Como funciona «Cadastro de Prazos» em «PIX Integrado»?

Caso o cliente não tenha o prazo Transferência Bancária criado, é necessário criar e após isso, vincular clientes que utilizarão o PIX em Cadastro > Movimento > Prazos.

### Como configurar «PIX Integrado» (Configuração dos Planos de Contas em Transações Financeiras)?

É necessário configurar a Taxa de Transferência conforme a imagem abaixo.
1 - Configurações;
2 - Transações Financeiras;
3 - Inserir os planos de conta referente a Taxa de Transferência;
4 - Transferência Bancária.

### Como funciona a integração «Operações PIX» com o webPosto?

Atenção! Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
Com as configurações realizadas conforma acima, o webPostoPDV já está habilitado para receber pagamentos via QRCode do webPostoPIX.
Na tela irá aparecer um QRCode para pagamento e clicando em F6 - Copia e Cola, é possível copiar e colar o link do pagamento.

### Como funciona «PIX Pré-Pago / Pré-venda» em «Operações PIX»?

Essa opção permite ao usuário realizar um PIX antes da venda, pois o sistema irá enviar um SMS ou emitir um cupom com os dados para realizar a operação.

### Como funciona «Cadastro de Funcionário» em «Operações PIX»?

Verificar as permissões associadas ao PIX Pré-Venda no cadastro de função ou funcionário.
Ao consultar clique em PIX Pré-Venda.
Preencha a descrição e insira o valor desejado e clique em [Incluir]
Após incluso, é possível enviar um SMS, enviar por e-mail, reimprimir, ou copiar e colar o link para quem for realizar o PIX.
Feito isso, assim que o pagamento for realizado será marcada flag "Pago" e basta clicar em [Incluir]
Voltando para a tela de vendas em "Forma de Pagamento", selecionar [PIX Pré-Pago]
Após selecionado a opção [2] - PIX Pré-Pago clique em confirmar e será exibida a linha, então é só selecionar e clicar em utilizar.
Pronto, lançamento realizado! Agora é só clicar em [Confirmar]

### Como funciona «PIX - Últimas Transações» em «Operações PIX»?

Nesta tela no Menu Outros-[F5] é possível visualizar as 10 últimas transações que caíram na mais Pagamentos.
Também poderá reimprimir o comprovante.

### Como funciona «Visualizar em Mov. Conta» em «Operações PIX»?

Em Movimentação de Conta é possível visualizar os pagamentos realizados via PIX.

### Como funciona «PIX Copia e Cola» em «Operações PIX»?

Existe a opção para copiar e colar o PIX (PIX Copia e Cola) na tela do QRCode do webPostoPIX e na tela de PIX Pré-Venda. Basta clicar na Opção e copiada a chave.

### Como funciona a integração «PIX Cobrança» com o webPosto?

O PIX Cobrança representa uma alternativa inovadora para receber uma Fatura no webPosto (originada de uma Duplicata em Títulos a Receber > Duplicatas). Esse processo resultará na geração de um QR Code tanto na Fatura Financeira quanto no DANFE. Para realizar essa ação, basta seguir as etapas de configuração a seguir.
Atenção!
Para utilizar é necessário entrar em contato com o setor comercial para liberar o contrato de integração.
Em Cadastro do Cliente para gerar o QRCode, Juros, Multa, Redução e Desconto, configuração vinculada com o Cadastro de Conta e ao selecionar a Conta preencher as informações de ID PagPixBank e o tipo de juros, valores de juros, multa, redução e desconto em Dados.
E em Clientes, vincular clientes na aba de PagPixBank no cadastro de Contas.
A implementação só será possível se a Duplicata e/ou NFe vinculada a uma Duplicata não esteja vencida, caso esteja vencida será exibida uma mensagem para o usuário informando ao mesmo que não é possível gerar cobrança Pix de duplicata vencida.

### Como funciona «PIX Cobrança na Fatura Financeira» em «PIX Cobrança»?

Após o pagamento do PIX a duplicata a receber será baixada com o status “Recebida”.

### Como funciona «Realizar Cobrança em Lote» em «PIX Cobrança»?

No módulo de cobrança do painel do cliente, foi adicionado uma funcionalidade para gerar cobrança em lote, realizando o upload de um CSV com os dados das cobranças, contendo também um botão para download de um modelo CSV para preenchimento do cliente.


## Integração com a Mais Pagamentos > PIX Cobrança

### Como resolver «Erro ao gerar o QRcode do PagPix Cobrança»?

Solução: o endereço do cliente precisa estar devidamente configurado, onde por vezes está com o CEP sem o tamanho completo (Ex: 00.000-000)
Observação: o campo número pode estar preenchido como "SN"


## Integração com a Mais Pagamentos

### Como funciona a integração «PIX SaqPay» com o webPosto?

Este manual orienta a configuração e uso da integração entre o PIX da SaqPay e o Mais Pagamentos no webPosto, habilitando o recebimento via PIX com QR Code na tela de Troca de Valores do PDV e o saque do caixa em Dinheiro após a confirmação do pagamento.
Necessário entrar em contato com o comercial informando os dados: CNPJ, ClientId e ClientSecret

### Como configurar «PIX SaqPay»?

O SaqPay não possui chave PIX sendo necessário preencher com um “.”.
PIX-ATIVO: SIM
PIX-Chave:.

### Como funciona «Fluxo de funcionamento no webPostoPDV na tela de Troca de Valores» em «PIX SaqPay»?

Acesse a tela de Troca de Valores (Ctrl + Alt + T) e ao clicar em F12 - Transferência Bancária na tela de Troca de Valores para Entradas, o sistema agora:
1. Exibe a tela de seleção de prazo (caso haja mais de um configurado para transferência bancária)
2. Apresenta 3 opções de tipo de transferência:
  - PIX – Gera QR Code com base nas configurações do Mais Pagamentos.
  - PIX Pré-pago – Utiliza crédito PIX disponível
  - Lançamento Manual (PIX/TED/DOC) – Permite informar dados manualmente, sem QR Code
3. O usuário poderá registrar a saída com Dinheiro ou qualquer outra forma disponível.
QualityPDV_PAF_QP_t4o55JDdjc.mp4

