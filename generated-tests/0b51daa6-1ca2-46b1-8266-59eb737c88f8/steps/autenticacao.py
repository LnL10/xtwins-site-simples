from pytest_bdd import given, parsers, then, when
from pages.iniciar_sessao import IniciarSessao
from pages.lista_de_tarefas import ListaDeTarefas


@given('que não iniciei sessão e estou na página "Lista de tarefas"')
def preparar_sessao_nao_iniciada_e_abrir_lista_de_tarefas(page, app_url):
    ListaDeTarefas(page, app_url).preparar_e_abrir_lista_sem_sessao_2()


@when('seleciono a ligação "Iniciar sessão"')
def selecionar_ligacao_iniciar_sessao(page, app_url):
    ListaDeTarefas(page, app_url).selecionar_ligacao_iniciar_sessao()


@then('a página "Iniciar sessão" é apresentada')
def verificar_pagina_iniciar_sessao(page, app_url):
    IniciarSessao(page, app_url).confirmar_pagina_iniciar_sessao()


@given('que estou na página "Iniciar sessão"')
def estar_na_pagina_iniciar_sessao(page, app_url):
    IniciarSessao(page, app_url).abrir_pagina_iniciar_sessao()


@when('seleciono a opção "Continuar sem sessão"')
def continuar_sem_sessao(page, app_url):
    IniciarSessao(page, app_url).selecionar_opcao_continuar_sem_sessao()


@then('a página "Lista de tarefas" é apresentada')
def verificar_pagina_lista_de_tarefas(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_pagina_lista_de_tarefas()


@then('a ligação "Iniciar sessão" é apresentada')
def verificar_ligacao_iniciar_sessao(page, app_url):
    ListaDeTarefas(page, app_url).confirmar_ligacao_iniciar_sessao()


@given('que não iniciei sessão')
def preparar_sessao_nao_iniciada(page, app_url):
    pass


@when('abro a página "Iniciar sessão"')
def abrir_pagina_iniciar_sessao(page, app_url):
    IniciarSessao(page, app_url).abrir_pagina_iniciar_sessao()


@then('a opção "Continuar sem sessão" é apresentada')
def verificar_opcao_continuar_sem_sessao(page, app_url):
    IniciarSessao(page, app_url).confirmar_opcao_continuar_sem_sessao()


@given(parsers.parse('deixo os campos "{campo_email}" e "{campo_password}" vazios'))
def deixar_campos_vazios(page, app_url, campo_email, campo_password):
    IniciarSessao(page, app_url).esvaziar_campos_de_email_e_password_1(campo_password)
    IniciarSessao(page, app_url).esvaziar_campos_de_email_e_password_2(campo_email)


@when('seleciono o botão "Entrar"')
def selecionar_botao_entrar(page, app_url):
    IniciarSessao(page, app_url).selecionar_botao_entrar()


@then('permaneço na página "Iniciar sessão"')
def permanecer_na_pagina_iniciar_sessao(page, app_url):
    IniciarSessao(page, app_url).confirmar_pagina_iniciar_sessao()


@given(parsers.parse('introduzo credenciais incorretas nos campos "{campo_email}" e "{campo_password}"'))
def introduzir_credenciais_incorretas(page, app_url, campo_email, campo_password):
    IniciarSessao(page, app_url).esvaziar_campos_de_email_e_password_1(campo_password)
    IniciarSessao(page, app_url).esvaziar_campos_de_email_e_password_2(campo_email)


@then('vejo a página "Iniciar sessão"')
def ver_pagina_iniciar_sessao(page, app_url):
    IniciarSessao(page, app_url).confirmar_pagina_iniciar_sessao()
