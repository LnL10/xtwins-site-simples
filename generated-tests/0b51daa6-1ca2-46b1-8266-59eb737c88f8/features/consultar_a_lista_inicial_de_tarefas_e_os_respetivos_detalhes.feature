Feature: Consultar a lista inicial de tarefas e os respetivos detalhes

@XTW-235
Scenario: Consultar as tarefas iniciais, os respetivos detalhes e o contador
  Given que estou a utilizar um navegador novo
  When abro a página "Lista de tarefas"
  Then vejo a tabela com as colunas "Tarefa", "Prioridade", "Data limite" e "Ações"
  And vejo a tarefa "Rever requisitos" com prioridade "Alta", data limite "sem data limite" e estado "por fazer"
  And vejo a tarefa "Preparar demonstração" com prioridade "Média", data limite "31/12/2027" e estado "por fazer"
  And vejo a tarefa "Enviar relatório semanal" com prioridade "Baixa", data limite "sem data limite" e estado "concluída"
  And vejo a indicação "2 tarefas por fazer"
  And vejo a data limite de "Preparar demonstração" no formato "dd/mm/aaaa"