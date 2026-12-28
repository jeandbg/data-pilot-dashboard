# seis perguntas, seis métricas
# receita         - quanto foi vendido
# pedidos         - quantas compras concluídas
# ticket medio    - quanto cada pedido gerou?
# produtos        - quantas unidades saíram?
# clientes        - Quantos compradores únicos?
# cancelamento    - qual percentual foi cancelado?

from decimal import Decimal
import pandas as pd

# durante a aula o professor não deu os type hints, mas quando mostrou seu código,
# estava com eles e tudo em inglês. Achei adequado fazer assim também

# além disso, botei na ordem dos slides, conforme também acima, pra facilitar

# outro detalhe: o professor fez nos slides com floats, mas aqui importou Decimal
# acredito que a IA que ele usou tenha feito isso por ter se atentado que 
# estávamos lidando com dinheiro :P Resolvi deixar Decimal pelo mesmo motivo


def completed_orders(df: pd.DataFrame) -> pd.DataFrame:
    return df[df['status'] == 'concluido'].copy()

def total_revenue(df: pd.DataFrame) -> Decimal:
    valid = completed_orders(df)
    return Decimal(valid['receita'].sum())

def total_orders(df: pd.DataFrame) -> int:
    return completed_orders(df)['pedido_id'].nunique()

def average_ticket_value(df: pd.DataFrame) -> Decimal:
    orders = total_orders(df)
    if orders == 0:
        return Decimal(0)
    return total_revenue(df) / orders

def products_sold(df: pd.DataFrame) -> int:
    return int(completed_orders(df)['quantidade'].sum())

def unique_clients(df: pd.DataFrame) -> int:
    return completed_orders(df)['cliente_id'].nunique()

def cancellation_rate(df: pd.DataFrame):
    total = df['pedido_id'].nunique()
    cancelled = df.loc[df['status'] == 'cancelado', 'pedido_id'].nunique()
    return (cancelled/total*100) if total else 0.0


# função para alimentar o gráfico
def monthly_revenue(df: pd.DataFrame):
    valid = completed_orders(df)
    return valid.groupby('mes', as_index=False)['receita'].sum().sort_values('mes')