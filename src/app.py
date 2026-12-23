import pandas as pd
import plotly.express as px
import streamlit as st

from llm import ask_openrouter

from src.metrics import (
    average_ticket_value,
    monthly_revenue,
    revenue_per_client,
    top_cities,
    total_orders,
    total_revenue,
)

@st.cache_data

def load_data():
    return pd.read_csv("data/sales_clean.csv",sep=";",decimal=',')

def dashboard():
    df = load_data()

    with st.sidebar:
        st.subheader(":material/tune: Controle")
        st.caption("Filtre a Visualização")
        categories = st.pills(
            "Categorias",
            sorted(df["categoria"].unique()),
            selection_mode="multi",
            width="stretch",
            key="categories",
        )
    filtered_df = df[df["categoria"].isin(categories)] if categories else df

    data = monthly_revenue(filtered_df)

    with st.container(horizontal=True, horizontal_alignment="distribute",vertical_alignment="center"):
        with st.container(gap="xxsmall"):
            st.title(":material/space_dashboard: :violet[DataPilot]", anchor = False)
            st.caption("Visão consolidada das vendas por categoria e período.")
        st.badge("Painel de vendas", icon = ":material/space_dashboard:",color = "violet")

    st.space("small")

    revenue_panel, secondary_panel = st.columns([1.65, 1])
    revenue_panel.metric(
        ":violet-badge[:material/paid: Receita Total]:",
        f"R${total_revenue(filtered_df): ,.2f}",
        border = True,
        height=280,
        chart_data=data["receita"],
        chart_type="area",
    )

    with secondary_panel:
        st.metric(
            ":blue-badge[:material/receipt_long: Pedidos]:",
            total_orders(filtered_df),
            border=True,
            height=132,
        )

        st.metric(
            ":green-badge[:material/analytics: Ticket médio]:",
            f"R${average_ticket_value(filtered_df): ,.2f}",
            border=True,
            height=132,
        )

    st.metric(
        ":orange-badge[:material/person: Receita média por cliente]:",
        f"R${revenue_per_client(filtered_df): ,.2f}",
        border=True,
    )

    st.space("small")

    fig = px.line(data, x="mes", y="receita", markers=True)
    fig.update_traces(
        line={"color": "#cba6f7", "width": 3},
        marker={"color": "#b4befe", "size": 7},
        fill="tozeroy",
        fillcolor="rgba(203, 166, 247, 0.08)",
    )
    fig.update_layout(
        height=380,
        margin={"l": 20, "r": 20, "t": 20, "b": 16},
        hovermode="x unified",
        xaxis_title=None,
        yaxis_title=None,
    )
    fig.update_yaxes(tickprefix="R$ ", tickformat="~s")

    with st.container(border=True):
        with st.container(horizontal=True, horizontal_alignment="distribute",vertical_alignment="center"):
            st.subheader(":material/show_chart: Receita por mês")
            st.badge("Mensal", color="blue")
        st.plotly_chart(
            fig,
            width="stretch",
            config={"displayModeBar": False, "scrollZoom": False},
        )

    cities_fig = px.bar(
        top_cities(filtered_df),
        x="receita",
        y="cidade",
        orientation="h",
        text="receita",
    )
    cities_fig.update_traces(
        marker={"color": "#89b4fa", "cornerradius": 4},
        texttemplate="R$ %{x:,.0f}",
        hovertemplate="%{y}: R$ %{x:,.2f}<extra></extra>",
    )
    cities_fig.update_layout(
        height=320,
        margin={"l": 20, "r": 20, "t": 20, "b": 16},
        xaxis_title=None,
        yaxis_title=None,
    )
    cities_fig.update_xaxes(tickprefix="R$ ", tickformat="~s")
    cities_fig.update_yaxes(autorange="reversed")

    with st.container(border=True):
        with st.container(horizontal=True, horizontal_alignment="distribute",vertical_alignment="center"):
            st.subheader(":material/location_city: Top 5 cidades por receita")
            st.badge("Cidades", color="blue")
        st.plotly_chart(
            cities_fig,
            width="stretch",
            config={"displayModeBar": False, "scrollZoom": False},
        )

def data_chat():
    st.markdown(
        """
        <style>
        [data-testid="stChatMessage"] p { font-size: 1.15rem; line-height: 1.7; }
        [data-testid="stChatInput"] textarea { font-size: 1.1rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.title(":material/forum: :violet[Converse com os dados]", anchor=False)
    st.caption("Pergunte sobre os indicadores calculados no painel.")

    messages = st.session_state.setdefault("data_chat_messages", [])
    for message in messages:
        with st.chat_message(message["role"], avatar=message.get("avatar")):
            st.write(message["content"])

    if question := st.chat_input("Faça uma pergunta sobre os dados", submit_mode="disable"):
        messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant", avatar=":material/robot_2:"):
            with st.spinner("Consultando os dados..."):
                answer = ask_openrouter(question, load_data())
            st.write(answer)
        messages.append({"role": "assistant", "content": answer, "avatar": ":material/robot_2:"})


def main():
    st.set_page_config(
        page_title = "DataPilot",
        page_icon = ":material/analytics:",
        layout = "wide",
    )
    page = st.navigation(
        [
            st.Page(dashboard, title="Painel", icon=":material/space_dashboard:", default=True),
            st.Page(data_chat, title="Converse com os dados", icon=":material/forum:"),
        ]
    )
    page.run()


if __name__ == "__main__":
    main()