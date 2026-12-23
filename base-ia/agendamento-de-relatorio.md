# webPosto - Agendamento de relatório - Perguntas e Respostas


## Agendamento de relatório

### O que mostra o relatório «Agendamento de relatório» e como gerá-lo?

Esta página apresenta o Agendamento de Relatório do webPosto Retaguarda, recurso disponível para automatizar a geração e o envio de relatórios por e-mail ou WhatsApp. O conteúdo explica os requisitos de liberação, o funcionamento das sugestões de agendamento e o processo de ativação e configuração, incluindo dados do agendamento, expressão Cron, prompts e contatos de envio. Ao final, são apresentados exemplos práticos de utilização.

### Como funciona «Liberação» em «Agendamento de relatório»?

O agendamento de relatório não requer contrato nem tem custo para envio por e-mail.
Para envio por WhatsApp, é necessário ter o contrato de WhatsApp liberado e tokens da IA adquiridos para a rede.
Para liberar o contrato de WhatsApp, entre em contato com o setor comercial do webPosto e verifique os valores.

### Quais permissões são necessárias para «Agendamento de relatório»?

Para gerar o Agendamento de Relatório, o perfil do usuário deve ter a permissão de Agendamento de Relatório, disponível em Administração > Permissão.

### Para que serve «Agendamento de relatório»?

No webPosto Retaguarda, no módulo Relatório, o Agendamento de Relatório tem o objetivo de auxiliar o usuário que gera relatórios diariamente, automatizando a geração e otimizando o tempo. Os relatórios agendados podem ser enviados por e-mail ou por WhatsApp, quando o cliente possui integração com WhatsApp.

### Como funciona?

Com base nos relatórios mais utilizados pelo usuário, acessados em Relatórios > Mais utilizados, o Agendamento de Relatório é sugerido. O recurso analisa os relatórios mais gerados pelo usuário e sugere agendamentos conforme as gerações mais recorrentes.
As sugestões aparecem em Relatório > Agendamento de Relatório. Inicialmente, esses agendamentos são apresentados como inativos. Para ativar um agendamento, o usuário deve clicar na sugestão, editá-la conforme a necessidade e selecionar a flag Ativo.
Na imagem a seguir, é possível observar dois Agendamentos de Relatório ativos e um inativo.

### Como funciona «Ativar Agendamento de Relatório» em «Agendamento de relatório»?

Para ativar o Agendamento de Relatório, clique no agendamento que deseja ativar.
Após clicar, é possível editar o agendamento conforme a necessidade do usuário:
- Descrição: Informe um nome ou resumo para identificar o relatório agendado.
- Situação: Define se o agendamento está ativo ou inativo. Somente agendamentos ativos são executados.
- Agendamento CronMinutoHorasDia do mêsMêsDia da semana: Define a frequência e os horários de execução do relatório por meio de uma expressão Cron.Minuto: minuto da execução; Horas: hora da execução; Dia do mês: dia do mês; Mês: mês de execução; Dia da semana: dia da semana.
- Prompt: Informe o texto ou as instruções que serão utilizadas para orientar a geração do relatório agendado.Inserir o prompt é opcional; o agendamento de relatório funciona mesmo sem ele.
- E-mail: Informe o endereço de e-mail que receberá o relatório agendado.
- WhatsApp: Informe o número de WhatsApp que receberá as notificações ou o relatório agendado, quando essa opção estiver disponível (caso haja integração com WhatsApp). WhatsApp (Envios)
Não requer configuração de e-mail em Administração > Filial

