# Importando Biblioteca
import pandas as pd

# Json Com Dados
dados = [
  {
    "order_id": 1001,
    "customer": "Ana Silva",
    "date": "2024-01-15",
    "product": "Smartphone X",
    "category": "Eletrônicos",
    "quantity": 1,
    "price": 2500.00,
    "payment_method": "Cartão de Crédito",
    "status": "Entregue"
  },
  {
    "order_id": 1002,
    "customer": "João Pereira",
    "date": "2024-01-17",
    "product": "Notebook Y",
    "category": "Eletrônicos",
    "quantity": 1,
    "price": 4800.00,
    "payment_method": "Boleto",
    "status": "Cancelado"
  },
  {
    "order_id": 1003,
    "customer": "Mariana Costa",
    "date": "2024-02-02",
    "product": "Cafeteira Elétrica",
    "category": "Eletrodomésticos",
    "quantity": 2,
    "price": 350.00,
    "payment_method": "Pix",
    "status": "Entregue"
  },
  {
    "order_id": 1004,
    "customer": "Carlos Souza",
    "date": "2024-02-05",
    "product": "Fone Bluetooth",
    "category": "Eletrônicos",
    "quantity": 1,
    "price": 200.00,
    "payment_method": "Cartão de Crédito",
    "status": "Entregue"
  },
  {
    "order_id": 1005,
    "customer": "Fernanda Lima",
    "date": "2024-03-10",
    "product": "Geladeira Frost",
    "category": "Eletrodomésticos",
    "quantity": 1,
    "price": 3200.00,
    "payment_method": "Cartão de Crédito",
    "status": "Entregue"
  },
  {
    "order_id": 1006,
    "customer": "Lucas Rocha",
    "date": "2024-03-15",
    "product": "Micro-ondas",
    "category": "Eletrodomésticos",
    "quantity": 1,
    "price": 700.00,
    "payment_method": "Pix",
    "status": "Entregue"
  },
  {
    "order_id": 1007,
    "customer": "Ana Silva",
    "date": "2024-04-02",
    "product": "Smartphone X",
    "category": "Eletrônicos",
    "quantity": 3,
    "price": 2500.00,
    "payment_method": "Boleto",
    "status": "Entregue"
  },
  {
    "order_id": 1008,
    "customer": "Ricardo Alves",
    "date": "2024-04-12",
    "product": "Notebook Y",
    "category": "Eletrônicos",
    "quantity": 2,
    "price": 4800.00,
    "payment_method": "Cartão de Crédito",
    "status": "Entregue"
  },
  {
    "order_id": 1009,
    "customer": "Paula Mendes",
    "date": "2024-05-08",
    "product": "Smart TV 55",
    "category": "Eletrônicos",
    "quantity": 4,
    "price": 3500.00,
    "payment_method": "Pix",
    "status": "Entregue"
  },
  {
    "order_id": 1010,
    "customer": "João Pereira",
    "date": "2024-05-18",
    "product": "Fone Bluetooth",
    "category": "Eletrônicos",
    "quantity": 12,
    "price": 200.00,
    "payment_method": "Cartão de Crédito",
    "status": "Entregue"
  }
]

# Criando Um DataFrame
df = pd.DataFrame(dados)

# @title Tratando Dados

# Criando Uma Coluna Para Custo Total Produto
df["Total_Custo"] = df["price"] * df["quantity"]

# Convertendo Data Em DataTime
pd.to_datetime(df['date'])
df['date'] = pd.to_datetime(df['date'])

# Função Para Traduzir e Verificar Receita Por Mês
dias_ptbr = {'January':'Janeiro', 
             'February':'Fevereiro', 
             'March':'Março', 
             'April':'Abril', 
             'May':'Maio', 
             'June':'Junho', 
             'July':'Julho', 
             'August':'Agosto', 
             'September':'Setembro', 
             'October':'Outubro', 
             'November':'Novembro', 
             'December':'Dezembro'}
          
df["Mes"] = df['date'].dt.month_name().replace(dias_ptbr)

print("Receita Total Por Mês")
receita_mensal = df.groupby("Mes")["Total_Custo"].sum()

display(receita_mensal)

# Produtos e categorias mais vendidos
print("Produtos Mais Vendidos (Quantidade)")
produto_mais_vendido = df.groupby("product")["quantity"].sum().sort_values(ascending=False)
display(produto_mais_vendido)

print("Categoria Mais Vendidos (Quantidade)")
categoria_mais_vendido = df.groupby("category")["quantity"].sum().sort_values(ascending=False)
display(categoria_mais_vendido)

# Ticket Médio Clientes
print("Ticket Médio De Cada Cliente")
ticket_medio_clientes = df.groupby("customer")["price"].mean().sort_values(ascending=False)
display(ticket_medio_clientes)

# Percentual de pedidos cancelados

contagem_status = df['status'].value_counts()

# Acessando a contagem de "Entregue"
entregue_count = contagem_status.get('Entregue', 0)

# Acessando a contagem de "Cancelado"
cancelado_count = contagem_status.get('Cancelado', 0)

total = entregue_count + cancelado_count

porcentagem = (cancelado_count / total) * 100

print(f"Porcentagem De Cancelamento {porcentagem}%")

# Distribuição dos métodos de pagamento
metodos_pagamento = df.groupby(["product","category"])["payment_method"].sum().sort_values(ascending=False)

display(metodos_pagamento)
