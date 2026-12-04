Feature: Utilizar a aplicação sem iniciar sessão e guardar os dados no navegador

@XTW-233
Scenario: Abrir a página de início de sessão sem ter iniciado sessão
  Given que não iniciei sessão
  When abro a página "Iniciar sessão"
  Then a página "Iniciar sessão" é apresentada
  And a opção "Continuar sem sessão" é apresentada