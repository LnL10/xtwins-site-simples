# Testes automatizados (pytest-bdd + Playwright)

Pacote gerado pelo test-automator: um ficheiro `.feature` por caso de teste, as step definitions em `steps/`,
as páginas e locators em `pages/` e a configuração do browser em `conftest.py`.

## Cenários cobertos

- Abrir a página de início de sessão através da ligação na lista (`features/utilizar_a_aplicacao_sem_iniciar_sessao_e_guardar_os_dados_no_navegador.feature`)
- Prosseguir sem iniciar sessão (`features/utilizar_a_aplicacao_sem_iniciar_sessao_e_guardar_os_dados_no_navegador_2.feature`)
- Abrir a página de início de sessão sem ter iniciado sessão (`features/utilizar_a_aplicacao_sem_iniciar_sessao_e_guardar_os_dados_no_navegador_3.feature`)
- Gerir tarefas na lista sem iniciar sessão (`features/utilizar_a_aplicacao_sem_iniciar_sessao_e_guardar_os_dados_no_navegador_4.feature`)
- Consultar as tarefas iniciais, os respetivos detalhes e o contador (`features/consultar_a_lista_inicial_de_tarefas_e_os_respetivos_detalhes.feature`)
- Desmarcar uma tarefa concluída (`features/alterar_o_estado_de_conclusao_de_uma_tarefa.feature`)
- Apresentar uma mensagem para campos vazios (`features/iniciar_sessao_e_receber_feedback_sobre_credenciais_invalidas.feature`)
- Apresentar uma mensagem para credenciais incorretas (`features/iniciar_sessao_e_receber_feedback_sobre_credenciais_invalidas_2.feature`)
- Criar uma tarefa com a prioridade predefinida (`features/criar_validar_e_cancelar_uma_tarefa.feature`)

## Cenários saltados

- Terminar sessão e permanecer na lista de tarefas: O passo «Given que tenho sessão iniciada» pressupõe uma sessão já autenticada. É necessário um credential da aplicação, registado em Credentials e indicado no pedido.
- Marcar uma tarefa por fazer como concluída: elemento não localizado: And a caixa de seleção da tarefa com o estado "por fazer" na tabela está desmarcada
- Aceitar o endereço de correio eletrónico sem distinguir maiúsculas de minúsculas: elemento não localizado: Then a página "Lista de tarefas" é apresentada com o nome "Ana Silva" e a opção "Terminar sessão"
- Iniciar sessão com credenciais corretas: elemento não localizado: Then a página "Lista de tarefas" é apresentada com o nome "Ana Silva" e a opção "Terminar sessão"
- Impedir a criação de uma tarefa com um título inválido: elemento não localizado: Then é apresentado um erro de validação no formulário "Nova tarefa"
- Cancelar a criação de uma tarefa: elemento não localizado: And a tarefa "Tarefa a cancelar" não é apresentada na tabela
- A última tarefa é apagada: passo que não se consegue gerar: 'que abro a página "Lista de tarefas", cuja tabela mostra três tarefas': o valor '3' não aparece no passo
- Uma tarefa é apagada sem confirmação: passo que não se consegue gerar: 'que abro a página "Lista de tarefas", cuja tabela mostra três tarefas': o valor '3' não aparece no passo
- Criar uma tarefa sem sessão e confirmar que permanece após recarregar a página: o passo 'que não iniciei sessão e estou na página "Lista de tarefas"' já está definido com outro localizador, ou por outra definição que também o aceita, noutro cenário
- Apresentar de uma vez todos os erros de validação: o passo 'que não iniciei sessão e estou na página "Lista de tarefas"' já está definido com outro localizador, ou por outra definição que também o aceita, noutro cenário
- Impedir a criação de uma tarefa com uma data limite anterior ao dia atual: o passo 'que não iniciei sessão e estou na página "Lista de tarefas"' já está definido com outro localizador, ou por outra definição que também o aceita, noutro cenário
- Criar uma tarefa com prioridade e data limite: o passo 'é apresentada uma mensagem de confirmação na página "Lista de tarefas"' já está definido com outro localizador, ou por outra definição que também o aceita, noutro cenário

## Como correr

```bash
pip install -r requirements.txt
playwright install
APP_URL=https://lnl10.github.io/xtwins-site-simples/ pytest
```

`APP_URL` é o endereço da aplicação a testar; o código lê-o sempre do ambiente.

## Resultados no Xray

Cada cenário dos casos de teste publicados no Xray tem a tag com a chave do teste (`@<chave>`). Corra os testes
gerando o `cucumber.json` e importe-o para o Xray:

```bash
pytest --cucumberjson=cucumber.json
python scripts/import_xray_results.py
```

O script cria uma execução no Xray com os resultados e mostra a sua chave. Só usa a biblioteca padrão do Python;
o caminho do ficheiro pode ser dado como argumento (por omissão `cucumber.json`). Defina estas variáveis de
ambiente (uma API key do Xray Cloud; os valores nunca ficam no pacote):

- `XRAY_CLIENT_ID`
- `XRAY_CLIENT_SECRET`
