Feature: Utilizar a aplicação sem iniciar sessão e guardar os dados no navegador

@XTW-231
Scenario: Prosseguir sem iniciar sessão
  Given que estou na página "Iniciar sessão"
  When seleciono a opção "Continuar sem sessão"
  Then a página "Lista de tarefas" é apresentada
  And a ligação "Iniciar sessão" é apresentada