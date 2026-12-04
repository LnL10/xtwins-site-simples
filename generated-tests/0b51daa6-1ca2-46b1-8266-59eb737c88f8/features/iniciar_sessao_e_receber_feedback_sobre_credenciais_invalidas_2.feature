Feature: Iniciar sessão e receber feedback sobre credenciais inválidas

@XTW-242
Scenario: Apresentar uma mensagem para credenciais incorretas
  Given que estou na página "Iniciar sessão"
  And introduzo credenciais incorretas nos campos "Email" e "Password"
  When seleciono o botão "Entrar"
  Then a página "Iniciar sessão" é apresentada
  And vejo a página "Iniciar sessão"