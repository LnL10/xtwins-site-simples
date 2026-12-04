import re
from urllib.parse import urljoin

from playwright.sync_api import expect


class IniciarSessao:
    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

    def confirmar_pagina_iniciar_sessao(self):
        url = urljoin(self.app_url, '/xtwins-site-simples/login.html')
        expect(self.page).to_have_url(re.compile(re.escape(url) + r"/?(?:[?#].*)?$"))

    def abrir_pagina_iniciar_sessao(self):
        self.page.goto(urljoin(self.app_url, '/xtwins-site-simples/login.html'))

    def selecionar_opcao_continuar_sem_sessao(self):
        target = self.page.get_by_role("link", name="Continuar sem sessão", exact=True)
        target.click()

    def confirmar_opcao_continuar_sem_sessao(self):
        target = self.page.get_by_role("link", name="Continuar sem sessão", exact=True)
        expect(target).to_be_visible()

    def esvaziar_campos_de_email_e_password_1(self, valor_0):
        target = self.page.get_by_role("textbox", name="Email", exact=True)
        target.fill(valor_0)

    def esvaziar_campos_de_email_e_password_2(self, valor_0):
        target = self.page.get_by_role("textbox", name="Password", exact=True)
        target.fill(valor_0)

    def selecionar_botao_entrar(self):
        target = self.page.get_by_role("button", name="Entrar", exact=True)
        target.click()
