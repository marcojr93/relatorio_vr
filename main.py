import streamlit as st
import pandas as pd

from crewai import Crew
from agents.agente_validador import AgenteValidador
from agents.agente_exclusoes import AgenteExclusoes

from agents.agente_pagamento import AgentePagamento

from tabs.dashboard import dashboard
from tabs.extra import extra
from tabs.relatorio import relatorio

st.set_page_config(page_title="Análise de Base de Dados", layout="wide")
st.title("Leitura e Visualização da Planilha Excel")

uploaded_file = st.file_uploader("Faça upload da planilha Excel", type=["xlsx"])

if uploaded_file is not None:
	planilha = pd.ExcelFile(uploaded_file)
	# Instancia agentes
	agente_validador = AgenteValidador()
	agente_exclusoes = AgenteExclusoes()
	# Orquestração CrewAI
	crew = Crew(agents=[agente_validador, agente_exclusoes])
	dados_validados = agente_validador.run(planilha)
	elegiveis = agente_exclusoes.run(dados_validados)
	# Executa agente de pagamento para adicionar valor_total
	agente_pagamento = AgentePagamento()
	elegiveis = agente_pagamento.run(elegiveis, planilha)

	tab1, tab2, tab3 = st.tabs(["Dashboard", "Extra", "Relatório"])
	with tab1:
		dashboard(elegiveis, planilha)
	with tab2:
		extra(dados_validados, planilha)
	with tab3:
		relatorio(elegiveis, planilha)
else:
	st.info("Por favor, faça upload de um arquivo .xlsx para visualizar os dados.")