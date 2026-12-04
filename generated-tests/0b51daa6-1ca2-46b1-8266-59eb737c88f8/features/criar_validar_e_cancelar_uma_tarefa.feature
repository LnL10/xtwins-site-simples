Feature: Criar, validar e cancelar uma tarefa

@XTW-245
Scenario: Criar uma tarefa com a prioridade predefinida
  Given que não iniciei sessão e estou na página "Lista de tarefas"
  When seleciono a ligação "Nova tarefa"
  Then a página "Nova tarefa" é apresentada
  When preencho o campo "Título" com "Tarefa de visitante"
  And seleciono o botão "Guardar"
  Then a tarefa "Tarefa de visitante" é apresentada no fim da tabela da página "Lista de tarefas"
  And vejo a tarefa "Tarefa de visitante" com prioridade "Média" e data limite "sem data limite"
  And é apresentada uma mensagem de confirmação na página "Lista de tarefas"