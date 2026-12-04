Feature: Alterar o estado de conclusão de uma tarefa

@XTW-237
Scenario: Desmarcar uma tarefa concluída
  Given que estou na página "Lista de tarefas"
  And a indicação apresenta "2 tarefas por fazer"
  And a caixa de seleção da tarefa no estado "concluída" está marcada
  When desmarco a caixa de seleção da tarefa no estado "concluída"
  Then a linha da tabela da tarefa no estado "por fazer" apresenta a caixa de seleção desmarcada
  And a indicação apresenta "3 tarefas por fazer"