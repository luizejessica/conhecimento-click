# webPosto - Migração - Perguntas e Respostas


## Migração

### Como fazer a migração?

- Restauração do banco limpo
- Backup do banco de dados
- Restauração de banco limpo
- Realizar backup de um banco
- Como realizar o download migrador
- Como baixar o executável do Implantação
- Como configurar o Migrador
- Como converter os dados utilizando o migrador
- Formatando os dados nos padrões do webPosto
- Como enviar os dados para o servidor utilizando o Implantação
- Scripts úteis e planilha padrão para migração de dados

### O que é «Restauração do banco limpo» e como funciona?

1. Abrir o Sistema Gerenciador de Banco de Dados (SGBD) PgAdmin:
2. Selecione a instância e clique duas vezes, depois digite a senha do banco de dados, caso não tenha senha, poderá prosseguir:
3. Depois de conectado, clique com o botão direito em Database, e depois, New Database, em seguida coloque o nome do banco (posto), e clique em Ok:
4. Depois de criado o banco de dados, clique com o botão direito em cima do nome posto (banco de dados que você criou):
5. E em seguida, selecione o arquivo do banco de dados limpo (download do banco limpo está no link), e clique em Restore:
Link:https://s3.amazonaws.com/arquivo.qualityautomacao.com.br/Retaguarda/Migrador/webposto.backup
1. Em seguida, aguarde a restauração do banco de dados e clique em Done:

### O que é «Backup do banco de dados» e como funciona?

1. Abrir o Sistema de Gerenciamento de Banco de Dados (SGBD) pgAdmin.
2. Dê um duplo clique na instância 'localhost:5432' e, em seguida, insira a senha do servidor PostgreSQL quando solicitado.
3. Após se conectar ao pgAdmin, navegue até 'Databases' e, em seguida, clique com o botão direito do mouse no banco de dados ('posto') desejado para o backup. Selecione a opção 'Backup'.
4. Dentro da janela de backup, escolha a pasta de destino para salvar o arquivo de backup e então clique em 'Backup'. Após a conclusão do processo, clique em 'Done' para finalizar.

### Como funciona «Realização de backup do SQL Server» em «Backup do banco de dados»?

1. Abrir o Sistema de Gerenciamento de Banco de Dados (SGBD) SQL Server.
2. Realize o login inserindo seu nome de usuário e senha. Se não houver uma senha definida, utilize a autenticação do Windows. Após inserir as credenciais, clique em 'Conectar' para acessar o sistema.
3. Navegue até a pasta 'Banco de Dados' e clique com o botão direito do mouse no banco de dados desejado. Em seguida, selecione a opção 'Tarefas' e escolha 'Fazer Backup'.
4. Clique no botão 'Adicionar' e, em seguida, selecione o destino desejado para salvar o arquivo de backup. Após selecionar o destino, atribua um nome ao arquivo e clique em 'OK' para iniciar o processo de backup.
5. Após o backup ser concluído, clique em 'OK' para finalizar o processo.

### Como funciona «Realização de backup do Firebird» em «Backup do banco de dados»?

1. Abrir o Sistema de Gerenciamento de Banco de Dados (SGBD) Ibexpert.
2. Na barra de ferramentas, clique em "Serviços" e, em seguida, selecione "Backup Database”.
3. Na janela de configuração do backup, é necessário especificar detalhes como o local de destino para salvar o arquivo de backup, o nome do arquivo e, em seguida, clicar em "Start backup" para iniciar e finalizar o processo de backup.

### O que é «Restauração de banco limpo» e como funciona?

Neste arquivo, estaremos mostrando como é feito a restauração de um banco limpo, para que seja feita a migração de dados.
1.1. Abrir o Sistema Gerenciador de Banco de Dados (SGBD) PgAdmin:
1.2. Selecione a instância e clique duas vezes, depois digite a senha do banco de dados, caso não tenha senha, poderá prosseguir:
1.3. Depois de conectado, clique com o botão direito em Database, e depois, New Database, em seguida coloque o nome do banco (posto), e clique em Ok:
1.4. Depois de criado o banco de dados, clique com o botão direito em cima do nome posto (banco de dados que você criou):
1.5. E em seguida, selecione o arquivo do banco de dados limpo (download do banco limpo está no link), e clique em Restore:
https://s3.amazonaws.com/arquivo.qualityautomacao.com.br/Retaguarda/Migrador/webposto.backup
1.6. Em seguida, aguarde a restauração do banco de dados e clique em Done:

### O que é «Realizar backup de um banco» e como funciona?

Neste tópico mostraremos como fazer um backup nos três SGBD’s mais usados (Postgres, SQL Server e Firebird):
1. Realização de backup do Postgres.
1.1. Abrir o Sistema de Gerenciamento de Banco de Dados (SGBD) pgAdmin.
1.2. Dê um duplo clique na instância 'localhost:5432' e, em seguida, insira a senha do servidor PostgreSQL quando solicitado.
1.3. Após se conectar ao pgAdmin, navegue até 'Databases' e, em seguida, clique com o botão direito do mouse no banco de dados ('posto') desejado para o backup. Selecione a opção 'Backup'.
1.4. Na janela de backup, escolha a pasta de destino para salvar o arquivo de backup e então clique em 'Backup'. Após a conclusão do processo, clique em 'Done' para finalizar.
1. Realização de backup do SQL Server:
2.1. Abrir o Sistema de Gerenciamento de Banco de Dados (SGBD) SQL Server.
2.2. Realize o login inserindo seu nome de usuário e senha. Se não houver uma senha definida, utilize a autenticação do Windows. Após inserir as credenciais, clique em 'Conectar' para acessar o sistema.
2.3. Navegue até a pasta 'Banco de Dados' e clique com o botão direito do mouse no banco de dados desejado. Em seguida, selecione a opção 'Tarefas' e escolha 'Fazer Backup'.
2.4. Clique no botão 'Adicionar' e, em seguida, selecione o destino desejado para salvar o arquivo de backup. Após selecionar o destino, atribua um nome ao arquivo e clique em 'OK' para iniciar o processo de backup.
2.5. Após o backup ser concluído, clique em 'OK' para finalizar o processo.
1. Realização de backup do Firebird.
3.1. Abrir o Sistema de Gerenciamento de Banco de Dados (SGBD) Ibexpert.
3.2. Na barra de ferramentas, clique em "Serviços" e, em seguida, selecione "Backup Database”.

### Como realizar o download migrador?

Nesta página segue a orientação de como baixar e instalar o migrador:
1.1. Clique no link: http://arquivo.qualityautomacao.com.br/Retaguarda/Migrador/
1.2. Depois clique em ‘migrador-1.0.0.msi’:
1.3. Clique no Instalador gerado, depois ‘Mais informações’, e em seguida, ‘Executar assim mesmo’:
f) Em seguida, clique em ‘Next’ > ‘Next’ > Install > Autorize o Windows clicando em ‘Sim’ > ‘Finish’:
g) Com isso, o migrador estará no caminho C:\Program Files\migrador.

### Como baixar o executável do Implantação?

Neste tópico iremos mostrar onde está e como baixar o executável do Implantação, ferramenta usada para subir os dados para a nuvem.
1.1. Clique no seguinte link: http://arquivo.qualityautomacao.com.br/Retaguarda/Migrador/
1.2. Após acessar o link, clique no arquivo "implantação.exe".
1.3. Em seguida, clique em "Download" e selecione a opção "Manter" para baixar o arquivo.

### Como configurar o Migrador?

Depois da instalação, devemos configurar o migrador de acordo com o banco que será usado. No momento, é possível fazer migrações de 5 sistemas pelo migrador de forma automatizada, que são eles: Autosystem, SGA Petro, Emsys (estes são bancos Postgres), Metaposto e Xpert (estes são bancos Sql Server).
1. Configurar o migrador para Postgres.
1.1. Selecione o sistema de banco de dados para restauração.
1.2. Em seguida, preencha todos os campos obrigatórios, incluindo o localhost, a porta, o nome do banco de dados restaurado, o usuário e a senha do sistema de gerenciamento de banco de dados (Postgres). Por fim, clique no botão "Conectar" para concluir o processo de configuração.
2. Configurar o migrador para SQL Server.
2.1. Selecione o sistema de banco de dados para restauração.
2.2. Em seguida, se a autenticação do Windows estiver selecionada, preencha apenas a porta e o nome do banco de dados restaurado. Se não estiver selecionada, preencha todos os campos necessários, incluindo o localhost, a porta, o nome do banco de dados restaurado, o nome de usuário e a senha do sistema de gerenciamento de banco de dados (SQL Server). Por último, clique em "Conectar" para concluir o processo de configuração.

### Como converter os dados utilizando o migrador?

Iremos ensinar como tratar os dados de forma automatizada pelo migrador:
1.1. Após a conexão com o banco de dados do cliente, irá aparecer a seguinte tela:
-Banco exist.: Caso o banco limpo do WebPosto já esteja restaurado, clique nesta opção.
-Banco local: Caso não esteja criado o banco, clique nesta opção.
Nesta opção, você irá poder fazer as seguintes ações:
-Criar o banco de dados no postgres, já restaurando o banco limpo (OBS: lembrando que no nome do banco, não pode ter espaços ou letras maiúsculas);
-Poderá fazer o login no banco criado;
-Ou excluir o banco de dados, caso tenha criado errado.
-Banco remoto: Caso o cliente não tenha o postgres instalado na máquina, esta opção poderá ser utilizada. Nesta opção é criado um banco na nuvem, esse banco é criado somente para ser feita a migração.
1.2. Após a criação do banco de dados e já restaurado o banco limpo, em ‘Banco Alvo’, preencha com as informações corretas do seu postgres, com o host da máquina, porta do banco, nome do banco criado, usuário e senha do postgres.
1.3. Em seguida, depois de preenchido, marque as flags de dados que queira migrar, e clique no botão migrar, e estará finalizado a conversão de dados do sistema anterior para o WebPosto nos padrões devidos.

### O que é «Formatando os dados nos padrões do webPosto» e como funciona?

Neste passo, iremos ensinar como formatar os dados para que eles fiquem nos padrões do sistema webPosto:
Link para download da planilha padrão webPosto: https://s3.amazonaws.com/arquivo.qualityautomacao.com.br/Retaguarda/Migrador/webPosto_planilha.xlsx
OBS: Os nomes em parênteses representam as colunas do banco de dados do Webposto.
1. Clientes
1.1. Código (cli_cod_a): O preenchimento deste campo no webposto é obrigatório, portanto, precisam estar formatados da seguinte forma: Devem estar com cinco (5) dígitos, não pode conter códigos duplicados, e não pode conter letras e caracteres especiais.
Obs: Caso algum código já esteja cadastrado no sistema webposto, eles devem ser alterados no banco por um código inexistente.
1.2. Nome Fantasia (cli_nome_a): O preenchimento deste campo no webposto é obrigatório, portanto, precisam estar formatados da seguinte forma: Devem estar com letras maiúsculas e não podem conter caracteres especiais.
1.3. Razão Social (cli_rsocial_a): O preenchimento deste campo no webposto é obrigatório, portanto, precisam estar formatados da seguinte forma: Devem estar com letras maiúsculas e não podem conter caracteres especiais.
1.4. Tipo de Pessoa (cli_pessoa_a): O preenchimento deste campo no webposto é obrigatório, portanto, precisam estar formatados da seguinte forma: “FÍSICA” para clientes que possuem CPF e “JURÍDICA” para clientes que possuem CNPJ.
1.5. CPF (cpf): O preenchimento deste campo no webposto é obrigatório, portanto, precisam estar formatados da seguinte forma: “000.000.000-00”, e não devem conter cpf duplicados.
Obs: Caso haver cpf já cadastrado no sistema webposto, este cliente pode ser excluído do banco de dados.
1.6. CNPJ (cgc): O preenchimento deste campo no webposto é obrigatório, portanto, precisam estar formatados da seguinte forma: “00.000.000/0000-00”, e não devem conter cnpj duplicados.
Obs: Caso haver cnpj já cadastrado no sistema webposto, este cliente pode ser excluído do banco de dados.
1.7. Inscrição Estadual (inscest): Este não é obrigatório, porém não precisa de nenhuma formatação.

### Como enviar os dados para o servidor utilizando o Implantação?

Neste arquivo, iremos resumir como enviar os dados utilizando o executável do Implantação para a nuvem.
1. Abrir o sistema Quality Implantação e clicar em “Conectar DB”.
2. Preencher obrigatoriamente todos os campos com os dados do banco de dados. E em seguida clicar em conectar.
3. Preencha os campos "usuário" e "senha" com suas credenciais da rede e, em seguida, clique em confirmar.
4. Selecione o campo que deseja migrar e clique no botão de avanço para enviar os dados ao sistema de retaguarda. É recomendável marcar um campo de cada vez.
5. No campo cliente e fornecedor, selecione todos os itens e, em seguida, clique no botão de avanço para migrar todos os clientes, e aguarde a mensagem “Registros incluídos com sucesso!”.
Obs: É recomendável que, antes de marcar na flag ‘Todos', fazer o teste se é migrado um cliente ou fornecedor, se for migrado, poderá clicar posteriormente na flag 'Todos’, caso dê algum erro, será necessário ajustar no banco de dados.
6. No campo de produtos, inicie o processo clicando no botão de avançar. Em seguida, selecione todos os cadastros de Pis/Cofins. Depois, na tela de tributos ICMS, marque todos os tributos e avance clicando no botão de avançar. Em seguida, selecione todos os grupos de produtos e continue clicando no botão de avançar. Na tela de produtos, marque todos os itens e prossiga da mesma forma. Por fim, na tela de códigos de barras dos produtos, finalize a migração clicando no botão de avançar.
Obs: Como na tela de clientes, na tela de produtos, é recomendável fazer o teste em um produto primeiro, para depois clicar em ‘Todos’.
Na tela de Códigos de barras, não é necessário fazer a migração pois esses códigos são migrados automaticamente na tela de produtos.

### O que é «Scripts úteis e planilha padrão para migração de dados» e como funciona?

Aqui será mostrado alguns scripts e consultas de banco de dados de outros sistemas. E uma planilha padrão para migração:
1. Neste link a seguir, é possível fazer o download de uma pasta que contém algumas consultas dos bancos de dados que já foram migrados por nós. Existe também neste arquivo alguns selects, updates ou deletes salvos, que podem ser usados no processo da migração.
https://arquivo.qualityautomacao.com.br/Retaguarda/Migrador/Conversões e consultas.rar
1. Para caso aconteça alguma dificuldade na coleta do backup do banco de dados do cliente, foi feita uma planilha padrão com todas as colunas que precisamos para ser realizada a migração. Segue o link para download da planilha:
https://arquivo.qualityautomacao.com.br/Retaguarda/Migrador/webPosto_planilha.xlsx

