# webPosto - WP PDV AutoAtendimento (Windows) - Perguntas e Respostas


## WP PDV AutoAtendimento (Windows)

### O que é «WP PDV AutoAtendimento (Windows)» e como funciona?

Este material visa mostrar a configuração do PDV Autoatendimento utilizado no fluxo de pedidos e pagamento antes do consumo, e também no modo Papa Filas. A Instalação do PDV é a mesma do Instalação e Configuração (WP PDV), o que muda são alguns parâmetros (Chaves de Configuração do PDV e configuração das Imagens).

### Como funciona «Cadastro de Produtos» em «WP PDV AutoAtendimento (Windows)»?

O campo Posição Touch e o Preço de Venda deverão ser maior do que 0.

### Como configurar «WP PDV AutoAtendimento (Windows)»?

O PDV será do Tipo Conveniência e será necessário configurar algumas chaves do grupo RESTAURANTE.
RES-PDV de AutoAtendimento
Para ativar o AutoAtendimento marque a chave acima como SIM
RES-Código usuário para Login no sistema de AutoAtendimento
Deverá ser criado um cadastro de Funcionário e informar a referência em nesta chave
RES-PDV de AutoAtendimento - Permite adicionar produtos pelo código de barras
Habilita a busca do produto pelo código de barras.

### Como funciona «Imagens» em «WP PDV AutoAtendimento (Windows)»?

Em C:\Quality\Imagens\AutoAtendimentoestão as pastas com as Imagens que serão exibidas no PDV Autoatendimento, as pastas são organizadas da seguinte forma:
- Cabeçalho de Venda (JPG)
- Grupos (JPG e PNG)
- Início (JPG)
- Produtos (JPG e PNG)
Os Grupos e Imagens deverão ser nomeados com os códigos de referência do Retaguarda com 5 dígitos.

### Como funciona «Papa Filas» em «WP PDV AutoAtendimento (Windows)»?

Para utilizar o PDV Autoatendimento como um Papa Filas basta marcar a chave abaixo como NÃO.

