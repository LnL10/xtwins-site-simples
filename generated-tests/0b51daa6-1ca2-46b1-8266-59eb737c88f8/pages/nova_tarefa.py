import re
from urllib.parse import urljoin

from playwright.sync_api import expect


class NovaTarefa:
    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

    def confirmar_pagina_nova_tarefa(self):
        url = urljoin(self.app_url, '/xtwins-site-simples/nova-tarefa.html')
        expect(self.page).to_have_url(re.compile(re.escape(url) + r"/?(?:[?#].*)?$"))

    def preencher_titulo_da_nova_tarefa(self, valor_0):
        target = self.page.get_by_role("textbox", name="Título", exact=True)
        target.fill(valor_0)

    def selecionar_botao_guardar_tarefa(self):
        target = self.page.get_by_role("button", name="Guardar", exact=True)
        target.click()
