# webPosto - WP Conveniência (PDV) - Perguntas e Respostas


## WP Conveniência (PDV)

### Como fazer a configuração do webConveniência - PDV Conveniência?

Nesta página obtemos um conjunto de configurações do PDV Conveniência.

### Como funciona «Cadastro de Conveniência (PDV)» em «Configuração do webConveniência - PDV Conveniência»?

Deve ser cadastrado um PDV do Tipo Conveniência, deve-se também configurar os parâmetros de Centro de Custo e Estoque, para separar os produtos que serão vendidos.
Após ter feito o cadastro, basta preencher na configuração do PDV em C:\Quality\Conf\PDVe preencher com o código do PDV configurado

### Como configurar «Configuração do webConveniência - PDV Conveniência»?

Dentro do cadastro de Produtos na aba Touch é configurada a imagem que será exibida e a posição deste produto na tela. Se quiser organizar a posição de acordo com os produtos mais vendidos basta configurar todos os produtos a serem exibidos com o mesmo número. Para o produto não aparecer na tela inicial, preencha o campo Posição Touch com o número 0.

### Como configurar «Configuração do webConveniência - PDV Conveniência» (Chaves de Configuração do PDV Conveniência)?

[PDV-Exibir grupos de produtos na tela principal] =SIM A chave acima quando marcada como SIM permite organizar os produtos por Grupo na tela principal, como na imagem abaixo:
Atenção! A chave abaixo deverá estar como NÃO, para desabilitar os bicos na tela.
[CBC-Utiliza Concentrador] = NÃO
Caso marcado como NÃO ficará igual à imagem abaixo:

### Como funciona «[PDV-Bloqueia Vendas p/ um Centro de Custo específico]» em «Configuração do webConveniência - PDV Conveniência»?

Para travar na conveniência somente os produtos pertinentes, marque a chave acima como SIM. E informe o número de referência do centro de custo na chave [PDV-Centro de Custo específico p/ venda]

### O que é «Acessando e conhecendo Conveniência» e como funciona?

Após realizar as configurações o acesso ao conveniência é utilizando o mesmo login de funcionário do PDV.

### Como funciona «Tela inicial» em «Acessando e conhecendo Conveniência»?

1 - Lista de produtos 2 - Digitação 3 -Outras funcionalidades

### Como fazer a configuração de Balanças?

No cadastro de produto deve ser marcada a opção Balança e também pode ser configurado os dias de vencimento.

### Como funciona «Comunicação com a balança RAMUZA ATENA II» em «Configuração de Balanças»?

Clique em ">" abaixo para expandir o conteúdo.
Para balança RAMUZA ATENA II.
Ao importar o arquivo do retaguarda deverá ser utilizado a compatibilidade com o modelo FILIZOLA;
Segue passo a passo para importar a carga de produtos na balança RAMUZA ATENA II:
1- Com a balança conectada a rede interna (cabeada) abra o programa instalado da balança RAMUZA 2.0;
1.1- Após abrir selecione a opção CUSTOMIZAR ARQUIVO;
1.1.1- Carregue o arquivo exportado do retaguarda compatível com o modelo FILIZOLA;
1.1.2- Selecione o formato do arquivo deverá ser FILIZOLA (Windows-1252);
1.2- Após importação deverá enviar os arquivos a balança em Base de Dados(D) > PLU(P) onde deverá exibir todos os produtos importados;
1.2.1- Confirmando os dados dos produtos na tela selecione a opção ETHERNET;
1.2.2- Após selecionar ETHERNET será direcionado para a tela principal onde deverá selecionar a balança que deseja enviar os dados e em seguida selecionar em EXECUTAR;
2.1- Para configurar o código de barras no programa da RAMUZA como tipo 6 deverá inserir em Parâmetros(P) > Especificações(S) e inserir na descrição B1-Código de barras etiqueta acumulativa o tipo 6 e marcar em Importa/Exportar conforme imagem abaixo:
2.1.1- Em seguida selecionar o botão ETHERNET será direcionado para a tela principal onde deverá selecionar a balança que deseja enviar os dados e em seguida selecionar em EXECUTAR;
Abaixo do botão executar possui um log informando que o envio foi finalizado;
CENSURA NOME CLIENTE ALTERADO.mp4
Antes de gerar o arquivo o sistema pergunta se deseja filtrar por Grupo. Caso o cliente tenha muitos produtos é aconselhável criar um grupo dos produtos que serão carregados no arquivo para a balança, e utilizar o filtro.

### Como configurar «Configuração de Balanças»?

Acesse o menu no caminho Configurações > Gerais > Balanças.

### Como funciona «Cadastro de Balança (disponível a partir da versão 26.4)» em «Configuração de Balanças»?

A partir da versão 26.4, está disponível uma tela dedicada para o cadastro de balanças no Retaguarda, permitindo o cadastro de múltiplas balanças vinculadas a diferentes PDVs. Isso possibilita, por exemplo, a utilização de duas balanças conectadas ao mesmo PDV para operações distintas.
Para acessar, navegue até Cadastros > Equipamentos > Balança.
A tela exibe uma grid com as balanças cadastradas, contendo as colunas: Ref., Descrição, Modelo, Porta, Velocidade, PDV e Ativo. Na parte inferior esquerda estão disponíveis os botões Incluir, Alterar, Excluir e Opções.
Incluir / Alterar
Ao clicar em Incluir ou selecionar um registro e clicar em Alterar, será aberta a tela de cadastro com os seguintes campos:
- Descrição: Campo digitável (letras e números, até 40 caracteres).
- Modelo: Combobox com as opções: Filizola, Toleto_Prix, Toledo_P05, Magna, Urano. Permite informar um valor diferente das opções listadas.
- Porta de Comunicação: Combobox com as opções de COM1 a COM16. Permite informar um valor diferente das opções listadas (até 20 caracteres).
- Velocidade: Combobox com as opções: 1200, 2400, 4800, 9600, 19200, 38400, 57600, 115200. Permite informar um valor diferente das opções listadas.
- PDV: Combobox com os PDVs cadastrados em Cadastros > PDV.
- Ativo: Checkbox. Marcado por padrão.
Todos os campos são obrigatórios. Ao confirmar, o sistema valida o preenchimento e exibe advertência caso algum campo esteja em branco.
O botão Importar, disponível ao lado do campo PDV, preenche automaticamente os campos Modelo, Porta de Comunicação e Velocidade com base nas configurações do PDV selecionado. Caso nenhum PDV esteja selecionado ao clicar em Importar, o sistema exibirá a mensagem: "Selecione um PDV para importar os dados de balança".
Excluir
Selecione uma balança na grid e clique em Excluir para remover o registro.
Opções

### Como funciona «Comunicação via Porta» em «Configuração de Balanças»?

Nas chaves de configurações do PDV filtre pelo grupo BALANÇA e configure as chaves da imagem abaixo. Estão homologados os modelos:
- Filizola
- Toledo Prix
- Toledo P05
- Magna
- Urano
Chaves de pista utilizadas somente para balanças via serial:
- BAL-Velocidade de Balança: A velocidade será a mesma configurada na balança.
- BAL-Modelo da Balança: Modelos homologados que comunicam via porta serial informados acima.
- BAL-Utiliza Balança: Habilita a função de leitura para todos os produtos que estiverem marcados como BALANÇA.
- BAL-Porta da Balança: A porta será exibida em GERENCIADOR DE DISPOSITIVOS ao conectar a balança no Windows.
Chaves de configuração do PDV do Grupo BALANCA

