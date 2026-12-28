# ordem de leitura do dashboard

# resumo primeiro, detalhes e interação depois

# topo      - título, período e filtros
# cards     - visão rápida de métricas
# gráficos  - comparações e evolução
# chat      - perguntas e explicações

import os

import plotly.express as px
import streamlit as st
import pandas as pd
from dotenv import load_dotenv
from openrouter import OpenRouter

from src.llm import (
    ask_openrouter,
    run_agent
)
from src.metrics import (
    average_ticket_value,
    monthly_revenue,
    total_orders,
    total_revenue    
)

@st.cache_data
def load_data():
    return pd.read_csv("data/sales_clean.csv", sep=";", decimal=",")

def main():
    st.set_page_config(
        page_title = "Data Pilot",
        page_icon = ":material/analytics:",
        layout = "wide",
    )
    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] {
            background:
                radial-gradient(ellipse at 85% 0%, rgba(37, 183, 154, 0.10), transparent 32%),
                #081D2B;
        }
        [data-testid="stHeader"] {
            background: transparent;
        }
        section[data-testid="stSidebar"] {
            background: #0B2635;
            border-right: 1px solid rgba(112, 170, 177, 0.18);
        }
        div.block-container {
            padding-top: 2rem;
        }
        [data-testid="stMetric"] {
            background: linear-gradient(145deg, #123444, #0E2937);
            border: 1px solid rgba(112, 170, 177, 0.20);
            border-radius: 14px;
            padding: 18px 20px;
        }
        [data-testid="stMetricLabel"] {
            color: #A9C3C7;
        }
        [data-testid="stMetricValue"] {
            color: #F0F7F6;
        }
        [data-testid="stChatMessage"] {
            background: #123444;
            border: 1px solid rgba(112, 170, 177, 0.18);
            border-radius: 12px;
        }
        [data-testid="stChatMessage"] p {
            font-size: 1rem;
            line-height: 1.6;
        }
        [data-testid="stChatInput"] textarea {
            font-size: 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    df = load_data()

    with st.sidebar:
        page = st.radio(
            "Menu",
            ["Painel DataPilot", "Chatbot DataPilot"],
            key="page",
        )
        if page == "Painel DataPilot":
            st.subheader(":material/tune: Controle")
            st.caption("Filtre a visualização")
            categories = st.pills(
                "Categorias",
                sorted(df["categoria"].unique()),
                selection_mode = "multi",
                width = "stretch",
                key = "categories"
            )

    if page == "Chatbot DataPilot":
        data_chat()
        return

    filtered_df = df[df['categoria'].isin(categories)] if categories else df

    data = monthly_revenue(filtered_df)

    with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
        with st.container(gap='xxsmall'):
            st.title(":material/space_dashboard: :green[DataPilot]", anchor=False)
            st.caption("Visão consolidada das vendas por categoria e período.")
        st.badge("Painel de vendas", icon=":material/space_dashboard:", color="green")

    st.space("small")

    revenue_panel, secondary_panel = st.columns([1.65,1])
    revenue_panel.metric(
        ":green-badge[:material/paid: Receita Total]",
        f"R$ {total_revenue(filtered_df):,.2f}",
        border=True,
        height=280,
        chart_data=data["receita"],
        chart_type="area"
    )

    with secondary_panel:
        st.metric(
            ":blue-badge[:material/receipt_long: Pedidos]",
            total_orders(filtered_df),
            border=True,
            height=132
        )

        st.metric(
            ":green-badge[:material/analytics: Ticket médio]",
            f"R$ {average_ticket_value(filtered_df): ,.2f}",
            border=True,
            height=132
        )
    
    st.space("small")

    fig = px.line(data, x="mes", y="receita", markers=True)
    fig.update_traces(
        line = {"color": "#25B79A", "width": 3},
        marker={"color": "#9AE6D4", "size": 7},
        fill="tozeroy",
        fillcolor="rgba(37,183,154,0.12)"
    )

    fig.update_layout(
        height=380,
        margin={"l":20, "r":20, "t":20, "b":16},
        hovermode="x unified",
        xaxis_title=None,
        yaxis_title=None,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#DCEAEC"},
    )

    fig.update_xaxes(
        gridcolor="rgba(137, 174, 180, 0.12)",
        zerolinecolor="rgba(137, 174, 180, 0.16)",
        tickfont={"color": "#A9C3C7"},
    )
    fig.update_yaxes(
        tickprefix="R$ ",
        tickformat="~s",
        gridcolor="rgba(137, 174, 180, 0.12)",
        zerolinecolor="rgba(137, 174, 180, 0.16)",
        tickfont={"color": "#A9C3C7"},
    )

    with st.container(border=True):
        with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
            st.subheader(":material/show_chart: Receita por mês")
            st.badge("Mensal", color="green")
        st.plotly_chart(
            fig,
            width="stretch",
            config={"displayModeBar": False, "scrollZoom": False}
        )


def data_chat():
    st.title(":material/forum: :green[Converse com os dados]", anchor=False)
    st.caption("Pergunte sobre os indicadores calculados no painel.")

    messages = st.session_state.setdefault("data_chat_messages", [])
    for message in messages:
        with st.chat_message(message["role"], avatar=message.get("avatar")):
            st.write(message["content"])

    if question := st.chat_input("Faça uma pergunta sobre os dados", submit_mode="disable"):
        messages.append({"role": "user", "content":question})
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant", avatar=":material/robot_2:"):
            with st.spinner("Consultando os dados..."):
                load_dotenv()
                api_key = os.getenv("OPENROUTER_API_KEY")
                if not api_key:
                    answer = "Defina OPENROUTER_API_KEY para conversar com os dados."
                else:
                    with OpenRouter(api_key=api_key) as client:
                        answer = run_agent(client, question, load_data())
            st.write(answer)
        messages.append({"role":"assistant", "content": answer, "avatar": ":material/robot_2:"})

if __name__ == "__main__":
    main()


