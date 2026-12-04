from pytest_bdd import given, parsers, then, when
from pages.lista_de_tarefas import ListaDeTarefas
from pages.nova_tarefa import NovaTarefa


@given('que não iniciei sessão e abro a página "Lista de tarefas"')
def preparar_sessao_nao_iniciada_e_abrir_lista(page, app_url):
    ListaDeTarefas(page, app_url).preparar_e_abrir_lista_sem_sessao_2()


@when('marco a caixa de seleção da tarefa "Rever requisitos"')
def marcar_caixa_de_selecao_da_tarefa(page, app_url):
    ListaDeTarefas(page, app_url).marcar_tarefa_rever_requisitos()


@then('a caixa de seleção da tarefa "Rever requisitos" está marcada')
def verificar_tarefa_marcada(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_tarefa_rever_requisitos_marcada()


@then(parsers.parse('a indicação de tarefas por fazer mostra "{quantidade}"'))
def verificar_indicacao_de_tarefas_por_fazer(page, app_url, quantidade):
    ListaDeTarefas(page, app_url).confirmar_quantidade_de_tarefas_por_fazer(quantidade)


@when('seleciono o botão "Apagar" da tarefa "Enviar relatório semanal"')
def apagar_tarefa(page, app_url):
    ListaDeTarefas(page, app_url).apagar_tarefa_enviar_relatorio_semanal()


@then('a tarefa "Enviar relatório semanal" deixa de ser apresentada na página "Lista de tarefas"')
def verificar_tarefa_removida(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_tarefa_enviar_relatorio_semanal_oculta()


@given('que estou a utilizar um navegador novo')
def utilizar_navegador_novo(page, app_url):
    pass


@when('abro a página "Lista de tarefas"')
def abrir_pagina_lista_de_tarefas(page, app_url):
    ListaDeTarefas(page, app_url).preparar_e_abrir_lista_sem_sessao_2()


@then('vejo a tabela com as colunas "Tarefa", "Prioridade", "Data limite" e "Ações"')
def verificar_colunas_da_tabela(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_colunas_da_tabela_de_tarefas_1()
    ListaDeTarefas(page, app_url).confirmar_colunas_da_tabela_de_tarefas_2()
    ListaDeTarefas(page, app_url).confirmar_colunas_da_tabela_de_tarefas_3()
    ListaDeTarefas(page, app_url).confirmar_colunas_da_tabela_de_tarefas_4()


@then(parsers.parse('vejo a tarefa "Rever requisitos" com prioridade "Alta", data limite "{data_limite}" e estado "por fazer"'))
def verificar_tarefa_por_fazer_sem_data_limite(page, app_url, data_limite):
    ListaDeTarefas(page, app_url).confirmar_detalhes_de_rever_requisitos_1()
    ListaDeTarefas(page, app_url).confirmar_detalhes_de_rever_requisitos_2()
    ListaDeTarefas(page, app_url).confirmar_detalhes_de_rever_requisitos_3(data_limite)


@then('vejo a tarefa "Preparar demonstração" com prioridade "Média", data limite "31/12/2027" e estado "por fazer"')
def verificar_tarefa_concluida_com_data_limite(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_detalhes_de_preparar_demonstracao_1()
    ListaDeTarefas(page, app_url).confirmar_detalhes_de_preparar_demonstracao_2()
    ListaDeTarefas(page, app_url).confirmar_detalhes_de_preparar_demonstracao_3()


@then(parsers.parse('vejo a tarefa "Enviar relatório semanal" com prioridade "Baixa", data limite "{data_limite}" e estado "concluída"'))
def verificar_tarefa_concluida_sem_data_limite(page, app_url, data_limite):
    ListaDeTarefas(page, app_url).confirmar_detalhes_de_enviar_relatorio_semanal_1()
    ListaDeTarefas(page, app_url).confirmar_detalhes_de_enviar_relatorio_semanal_2()
    ListaDeTarefas(page, app_url).confirmar_detalhes_de_enviar_relatorio_semanal_3(data_limite)


@then('vejo a indicação "2 tarefas por fazer"')
def verificar_indicacao_de_tarefas_pendentes(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_indicacao_de_duas_tarefas_por_fazer()


@then(parsers.parse('vejo a data limite de "Preparar demonstração" no formato "{formato_data}"'))
def verificar_formato_da_data_limite(page, app_url, formato_data):
    ListaDeTarefas(page, app_url).confirmar_formato_da_data_limite(formato_data)


@given('que estou na página "Lista de tarefas"')
def estar_na_pagina_lista_de_tarefas(page, app_url):
    ListaDeTarefas(page, app_url).preparar_e_abrir_lista_sem_sessao_2()
    ListaDeTarefas(page, app_url).confirmar_pagina_lista_de_tarefas()


@given(parsers.parse('a indicação apresenta "{indicacao}"'))
def verificar_texto_da_indicacao(page, app_url, indicacao):
    ListaDeTarefas(page, app_url).confirmar_quantidade_de_tarefas_por_fazer(indicacao)


@given('a caixa de seleção da tarefa no estado "concluída" está marcada')
def verificar_tarefa_concluida_marcada(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_detalhes_de_enviar_relatorio_semanal_1()


@when('desmarco a caixa de seleção da tarefa no estado "concluída"')
def desmarcar_tarefa_concluida(page, app_url):
    ListaDeTarefas(page, app_url).desmarcar_tarefa_concluida()


@then('a linha da tabela da tarefa no estado "por fazer" apresenta a caixa de seleção desmarcada')
def verificar_tarefa_por_fazer_desmarcada(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_tarefa_por_fazer_desmarcada()


@then(parsers.parse('a indicação apresenta "{indicacao}"'))
def verificar_indicacao_atualizada(page, app_url, indicacao):
    ListaDeTarefas(page, app_url).confirmar_quantidade_de_tarefas_por_fazer(indicacao)


@when('seleciono a ligação "Nova tarefa"')
def selecionar_ligacao_nova_tarefa(page, app_url):
    ListaDeTarefas(page, app_url).selecionar_ligacao_nova_tarefa()


@then('a página "Nova tarefa" é apresentada')
def verificar_pagina_nova_tarefa(page, app_url):
    NovaTarefa(page, app_url).confirmar_pagina_nova_tarefa()


@when(parsers.parse('preencho o campo "Título" com "{titulo}"'))
def preencher_titulo_da_tarefa(page, app_url, titulo):
    NovaTarefa(page, app_url).preencher_titulo_da_nova_tarefa(titulo)


@when('seleciono o botão "Guardar"')
def selecionar_botao_guardar(page, app_url):
    NovaTarefa(page, app_url).selecionar_botao_guardar_tarefa()


@then('a tarefa "Tarefa de visitante" é apresentada no fim da tabela da página "Lista de tarefas"')
def verificar_tarefa_no_fim_da_tabela(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_tarefa_de_visitante_na_tabela()


@then(parsers.parse('vejo a tarefa "Tarefa de visitante" com prioridade "{prioridade}" e data limite "{data_limite}"'))
def verificar_detalhes_da_tarefa_criada(page, app_url, prioridade, data_limite):
    ListaDeTarefas(page, app_url).confirmar_prioridade_e_data_limite_da_tarefa_de_visitante_1()
    ListaDeTarefas(page, app_url).confirmar_prioridade_e_data_limite_da_tarefa_de_visitante_2(prioridade)
    ListaDeTarefas(page, app_url).confirmar_prioridade_e_data_limite_da_tarefa_de_visitante_3(data_limite)


@then('é apresentada uma mensagem de confirmação na página "Lista de tarefas"')
def verificar_mensagem_de_confirmacao(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_mensagem_de_tarefa_criada()
