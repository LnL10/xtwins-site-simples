Feature: Utilizar a aplicação sem iniciar sessão e guardar os dados no navegador

@XTW-230
Scenario: Abrir a página de início de sessão através da ligação na lista
  Given que não iniciei sessão e estou na página "Lista de tarefas"
  When seleciono a ligação "Iniciar sessão"
  Then a página "Iniciar sessão" é apresentada