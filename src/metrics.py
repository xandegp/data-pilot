from decimal import Decimal
import pandas as pd

def completed_orders(df: pd.DataFrame) -> pd.DataFrame:
    return df[df['status']=='concluido'].copy()


def total_revenue(df: pd.DataFrame) -> Decimal:
    validos = completed_orders(df)
    return Decimal(validos['receita'].sum())


def total_orders(df: pd.DataFrame) -> int:
    return completed_orders(df)['pedido_id'].nunique()


def products_sold(df: pd.DataFrame) -> int:
    return int(completed_orders(df)['quantidade'].sum())


def unique_clients(df: pd.DataFrame) -> int:
    return completed_orders(df)['cliente_id'].nunique()


def average_ticket_value(df: pd.DataFrame) -> Decimal:
    orders = total_orders(df)
    if orders == 0:
        return Decimal(0)
    return total_revenue(df)/orders

def cancellation_rate(df: pd.DataFrame) -> Decimal:
    total = df['pedido_id'].nunique()
    cancelados = df.loc[df['status'] == 'cancelado', 'pedido_id'].nunique()
    return (cancelados/total*100) if total else 0.0

def monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    valid = completed_orders(df)
    return valid.groupby('mes', as_index = False)[['receita']].sum().sort_values(by="mes")


def revenue_per_client(df: pd.DataFrame) -> Decimal:
    clients = unique_clients(df)
    if clients == 0:
        return Decimal(0)
    return total_revenue(df)/clients


def top_cities(df: pd.DataFrame, limit: int = 5) -> pd.DataFrame:
    valid = completed_orders(df)
    return valid.groupby('cidade', as_index = False)[['receita']].sum().nlargest(limit, 'receita')


def top_products(df: pd.DataFrame, limit: int = 5) -> pd.DataFrame:
    valid = completed_orders(df)
    return valid.groupby('produto', as_index = False)[['quantidade', 'receita']].sum().nlargest(limit, 'quantidade')
