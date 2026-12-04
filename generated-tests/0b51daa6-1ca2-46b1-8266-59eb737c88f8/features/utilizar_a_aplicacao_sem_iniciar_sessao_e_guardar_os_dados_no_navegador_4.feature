Feature: Utilizar a aplicação sem iniciar sessão e guardar os dados no navegador

@XTW-234
Scenario: Gerir tarefas na lista sem iniciar sessão
  Given que não iniciei sessão e abro a página "Lista de tarefas"
  Then a página "Lista de tarefas" é apresentada
  When marco a caixa de seleção da tarefa "Rever requisitos"
  Then a caixa de seleção da tarefa "Rever requisitos" está marcada
  And a indicação de tarefas por fazer mostra "1"
  When seleciono o botão "Apagar" da tarefa "Enviar relatório semanal"
  Then a tarefa "Enviar relatório semanal" deixa de ser apresentada na página "Lista de tarefas"