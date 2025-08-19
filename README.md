# VRagent - Sistema de Cálculo de Vale-Refeição

## Descrição
O VRagent é uma aplicação web desenvolvida em Python com Streamlit para cálculo, análise e geração de relatórios de vale-refeição (VR) para colaboradores, considerando regras de admissões, férias, afastamentos, desligamentos e sindicatos. O sistema utiliza agentes orquestrados (CrewAI) para processar e validar os dados de uma planilha Excel, apresentando dashboards, relatórios e opções de download dos resultados.

## Principais Funcionalidades
- **Upload de planilha Excel** com dados de colaboradores, admissões, afastamentos, desligamentos, férias e validação.
- **Cálculo automático dos dias úteis trabalhados** por matrícula, considerando admissões, férias, afastamentos e desligamentos.
- **Exclusão automática de cargos não elegíveis** (aprendiz, estagiário, diretor).
- **Cálculo do valor total de VR** a ser pago, com base no sindicato/estado e dias trabalhados.
- **Dashboard interativo** com filtros, gráficos e resumo dos valores pagos.
- **Aba Extra**: mostra apenas colaboradores em férias, afastamento ou desligados.
- **Aba Relatório**: relatório detalhado com matrícula, admissão, sindicato, dias, valor diário, total, custo empresa (80%) e desconto profissional (20%), com download Excel formatado.

## Bibliotecas Utilizadas
- `streamlit`
- `pandas`
- `openpyxl`
- `plotly`
- `crewai`

Instale todas as dependências com:
```bash
pip install -r requirements.txt
```

## Como Executar
1. **Clone o repositório ou copie os arquivos para sua máquina.**
2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Execute a aplicação Streamlit:**
   ```bash
   streamlit run main.py
   ```
4. **Na interface web:**
   - Faça upload da planilha Excel no formato esperado (com abas: ativos, afastamentos, desligados, admissao_abril, validacao).
   - Navegue pelas abas: Dashboard, Extra e Relatório.
   - Baixe os relatórios em Excel conforme necessário.

## Estrutura Esperada da Planilha
- **ativos:** deve conter as colunas `matricula`, `cargo`, `sindicato`, `estado`, `dias_ferias` (se houver).
- **afastamentos:** deve conter `matricula` e a coluna de retorno (data de volta do afastamento).
- **desligados:** deve conter `matricula` e data de desligamento.
- **admissao_abril:** deve conter `matricula` e data de admissão.
- **validacao:** deve conter `sindicato`, `estado`, `dias_uteis`, e o valor diário do VR (ex: `valor_(r$)`).

## Resultado Esperado
- Visualização dos dados tratados e filtrados em abas interativas.
- Download de relatórios Excel, incluindo o relatório mensal formatado ("VR MENSAL 05.2025.xlsx") com cabeçalho preto e letras brancas.
- Cálculo correto dos dias úteis e valores de VR para cada colaborador, considerando todas as regras de negócio.

---

**Desenvolvido com CrewAI, Streamlit e Python.**
