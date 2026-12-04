Feature: Iniciar sessão e receber feedback sobre credenciais inválidas

@XTW-241
Scenario: Apresentar uma mensagem para campos vazios
  Given que estou na página "Iniciar sessão"
  And deixo os campos "Email" e "Password" vazios
  When seleciono o botão "Entrar"
  Then a página "Iniciar sessão" é apresentada
  And permaneço na página "Iniciar sessão"