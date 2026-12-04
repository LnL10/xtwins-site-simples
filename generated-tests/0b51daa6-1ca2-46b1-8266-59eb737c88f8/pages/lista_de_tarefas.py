import re
from urllib.parse import urljoin

from playwright.sync_api import expect


class ListaDeTarefas:
    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

    def preparar_e_abrir_lista_sem_sessao_2(self):
        self.page.goto(urljoin(self.app_url, '/xtwins-site-simples/tarefas.html'))

    def selecionar_ligacao_iniciar_sessao(self):
        target = self.page.get_by_role("link", name="Iniciar sessão", exact=True)
        target.click()

    def confirmar_pagina_lista_de_tarefas(self):
        url = urljoin(self.app_url, '/xtwins-site-simples/tarefas.html')
        expect(self.page).to_have_url(re.compile(re.escape(url) + r"/?(?:[?#].*)?$"))

    def confirmar_ligacao_iniciar_sessao(self):
        target = self.page.get_by_role("link", name="Iniciar sessão", exact=True)
        expect(target).to_be_visible()

    def marcar_tarefa_rever_requisitos(self):
        target = self.page.get_by_role("checkbox", name="Rever requisitos", exact=True)
        target.check()

    def confirmar_tarefa_rever_requisitos_marcada(self):
        target = self.page.get_by_role("checkbox", name="Rever requisitos", exact=True)
        expect(target).to_be_checked()

    def confirmar_quantidade_de_tarefas_por_fazer(self, valor_0):
        target = self.page.get_by_role("paragraph")
        expect(target).to_contain_text(valor_0)

    def apagar_tarefa_enviar_relatorio_semanal(self):
        target = self.page.get_by_role("row").filter(has_text="Enviar relatório semanal").get_by_role("button", name="Apagar", exact=True)
        target.click()

    def confirmar_tarefa_enviar_relatorio_semanal_oculta(self):
        target = self.page.get_by_role("cell", name="Enviar relatório semanal", exact=True)
        expect(target).to_be_hidden()

    def confirmar_colunas_da_tabela_de_tarefas_1(self):
        target = self.page.get_by_role("columnheader", name="Tarefa", exact=True)
        expect(target).to_be_visible()

    def confirmar_colunas_da_tabela_de_tarefas_2(self):
        target = self.page.get_by_role("columnheader", name="Prioridade", exact=True)
        expect(target).to_be_visible()

    def confirmar_colunas_da_tabela_de_tarefas_3(self):
        target = self.page.get_by_role("columnheader", name="Data limite", exact=True)
        expect(target).to_be_visible()

    def confirmar_colunas_da_tabela_de_tarefas_4(self):
        target = self.page.get_by_role("columnheader", name="Ações", exact=True)
        expect(target).to_be_visible()

    def confirmar_detalhes_de_rever_requisitos_1(self):
        target = self.page.get_by_role("checkbox", name="Rever requisitos", exact=True)
        expect(target).not_to_be_checked()

    def confirmar_detalhes_de_rever_requisitos_2(self):
        target = self.page.get_by_role("cell", name="Alta", exact=True)
        expect(target).to_be_visible()

    def confirmar_detalhes_de_rever_requisitos_3(self, valor_0):
        target = self.page.get_by_role("row").filter(has_text="Rever requisitos").get_by_role("cell", name="—", exact=True)
        valor_exibido = {"sem data limite": "—"}[valor_0]
        expect(target).to_have_text(valor_exibido)

    def confirmar_detalhes_de_preparar_demonstracao_1(self):
        target = self.page.get_by_role("checkbox", name="Preparar demonstração", exact=True)
        expect(target).not_to_be_checked()

    def confirmar_detalhes_de_preparar_demonstracao_2(self):
        target = self.page.get_by_role("cell", name="Média", exact=True)
        expect(target).to_be_visible()

    def confirmar_detalhes_de_preparar_demonstracao_3(self):
        target = self.page.get_by_role("cell", name="31/12/2027", exact=True)
        expect(target).to_be_visible()

    def confirmar_detalhes_de_enviar_relatorio_semanal_1(self):
        target = self.page.get_by_role("checkbox", name="Enviar relatório semanal", exact=True)
        expect(target).to_be_checked()

    def confirmar_detalhes_de_enviar_relatorio_semanal_2(self):
        target = self.page.get_by_role("cell", name="Baixa", exact=True)
        expect(target).to_be_visible()

    def confirmar_detalhes_de_enviar_relatorio_semanal_3(self, valor_0):
        target = self.page.get_by_role("row").filter(has_text="Enviar relatório semanal").get_by_role("cell", name="—", exact=True)
        valor_exibido = {"sem data limite": "—"}[valor_0]
        expect(target).to_have_text(valor_exibido)

    def confirmar_indicacao_de_duas_tarefas_por_fazer(self):
        target = self.page.get_by_text("2 tarefas por fazer", exact=True)
        expect(target).to_be_visible()

    def confirmar_formato_da_data_limite(self, valor_0):
        target = self.page.get_by_role("row").filter(has_text="Preparar demonstração").get_by_role("cell", name="31/12/2027", exact=True)
        pattern = re.escape(valor_0)
        pattern = pattern.replace(re.escape("dd"), r"\d{2}")
        pattern = pattern.replace(re.escape("mm"), r"\d{2}")
        pattern = pattern.replace(re.escape("aaaa"), r"\d{4}")
        expect(target).to_have_text(re.compile(pattern))

    def desmarcar_tarefa_concluida(self):
        target = self.page.get_by_role("checkbox", name="Enviar relatório semanal", exact=True)
        target.uncheck()

    def confirmar_tarefa_por_fazer_desmarcada(self):
        target = self.page.get_by_role("checkbox", name="Enviar relatório semanal", exact=True)
        expect(target).not_to_be_checked()

    def selecionar_ligacao_nova_tarefa(self):
        target = self.page.get_by_role("link", name="Nova tarefa", exact=True)
        target.click()

    def confirmar_tarefa_de_visitante_na_tabela(self):
        target = self.page.get_by_role("cell", name="Tarefa de visitante", exact=True)
        expect(target).to_be_visible()

    def confirmar_prioridade_e_data_limite_da_tarefa_de_visitante_1(self):
        target = self.page.get_by_role("checkbox", name="Tarefa de visitante", exact=True)
        expect(target).to_be_visible()

    def confirmar_prioridade_e_data_limite_da_tarefa_de_visitante_2(self, valor_0):
        target = self.page.get_by_role("row").filter(has_text="Tarefa de visitante").get_by_role("cell", name="Média", exact=True)
        expect(target).to_contain_text(valor_0)

    def confirmar_prioridade_e_data_limite_da_tarefa_de_visitante_3(self, valor_0):
        target = self.page.get_by_role("row").filter(has_text="Tarefa de visitante").get_by_role("cell", name="—", exact=True)
        valor_exibido = {"sem data limite": "—"}[valor_0]
        expect(target).to_have_text(valor_exibido)

    def confirmar_mensagem_de_tarefa_criada(self):
        target = self.page.get_by_text("Tarefa criada.", exact=True)
        expect(target).to_be_visible()
