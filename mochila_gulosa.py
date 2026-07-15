"""
Problema da Mochila 0/1 (0/1 Knapsack Problem)
Estrategia algoritmica: Heuristica Gulosa (Greedy)

Autor: Pedro Cássio Leal de Sousa
Disciplina: Topicos Especiais em Computacao - 2026.1
Professor: Joao Paulo - IFPI Campus Picos

------------------------------------------------------------------
DESCRICAO DO PROBLEMA
------------------------------------------------------------------
Temos uma mochila com capacidade maxima de peso W.
Temos um conjunto de n itens, cada um com um peso (w_i) e um valor (v_i).
Objetivo: escolher um subconjunto de itens que maximize o valor total
transportado, sem que a soma dos pesos ultrapasse a capacidade W.

Cada item so pode ser escolhido inteiro (0 ou 1 vez) -> por isso o nome
"Mochila 0/1".

------------------------------------------------------------------
MODELAGEM MATEMATICA
------------------------------------------------------------------
Variaveis de decisao:
    x_i in {0, 1} para i = 1..n
    (x_i = 1 se o item i for escolhido, 0 caso contrario)

Funcao objetivo (maximizar):
    max somatorio( v_i * x_i ), para i = 1..n

Restricao:
    somatorio( w_i * x_i ) <= W, para i = 1..n

------------------------------------------------------------------
ESTRATEGIA ALGORITMICA: HEURISTICA GULOSA
------------------------------------------------------------------
Este e um problema NP-Dificil. O metodo exato (programacao dinamica ou
branch and bound) garante a solucao otima, mas tem custo computacional
alto para instancias grandes.

A heuristica gulosa nao garante a solucao otima, mas encontra uma boa
solucao rapidamente (complexidade O(n log n), dominada pela ordenacao).

Ideia do algoritmo guloso:
    1. Calcular a razao valor/peso (v_i / w_i) de cada item.
    2. Ordenar os itens em ordem decrescente dessa razao.
    3. Percorrer a lista ordenada, adicionando o item na mochila
       sempre que ele couber (nao ultrapassar a capacidade restante).
    4. Parar quando todos os itens forem avaliados.

Esta heuristica prioriza os itens mais "eficientes" (que trazem mais
valor por unidade de peso), o que costuma gerar boas solucoes na
pratica, mesmo sem garantia de otimalidade.
"""

from dataclasses import dataclass


@dataclass
class Item:
    """Representa um item que pode ser colocado na mochila."""
    nome: str
    peso: float
    valor: float

    @property
    def razao(self) -> float:
        """Razao valor/peso, usada como criterio de 'ganancia' do algoritmo guloso."""
        return self.valor / self.peso


def mochila_gulosa(itens: list[Item], capacidade: float):
    """
    Resolve o problema da mochila 0/1 usando a heuristica gulosa
    baseada na razao valor/peso.

    Parametros:
        itens (list[Item]): lista de itens disponiveis.
        capacidade (float): capacidade maxima (peso) da mochila.

    Retorna:
        itens_escolhidos (list[Item]): itens selecionados pela heuristica.
        peso_total (float): soma dos pesos dos itens escolhidos.
        valor_total (float): soma dos valores dos itens escolhidos.
    """
    # Passo 1 e 2: ordenar os itens pela razao valor/peso, do maior para o menor.
    itens_ordenados = sorted(itens, key=lambda item: item.razao, reverse=True)

    itens_escolhidos = []
    peso_total = 0.0
    valor_total = 0.0

    # Passo 3: percorrer os itens ja ordenados, adicionando quando couber.
    for item in itens_ordenados:
        if peso_total + item.peso <= capacidade:
            itens_escolhidos.append(item)
            peso_total += item.peso
            valor_total += item.valor
        # Se nao couber inteiro, o item e simplesmente descartado
        # (pois estamos no modelo 0/1, nao fracionario).

    return itens_escolhidos, peso_total, valor_total


def imprimir_resultado(itens: list[Item], capacidade: float):
    """Executa a heuristica e imprime um relatorio legivel do resultado."""
    print("=" * 60)
    print("PROBLEMA DA MOCHILA 0/1 - HEURISTICA GULOSA")
    print("=" * 60)
    print(f"Capacidade da mochila: {capacidade}")
    print(f"Quantidade de itens disponiveis: {len(itens)}\n")

    print("Itens disponiveis (nome, peso, valor, razao valor/peso):")
    for item in itens:
        print(f"  - {item.nome:12s} peso={item.peso:6.2f}  valor={item.valor:6.2f}  razao={item.razao:5.2f}")

    escolhidos, peso_total, valor_total = mochila_gulosa(itens, capacidade)

    print("\nItens escolhidos pela heuristica:")
    if not escolhidos:
        print("  Nenhum item coube na mochila.")
    for item in escolhidos:
        print(f"  - {item.nome:12s} peso={item.peso:6.2f}  valor={item.valor:6.2f}")

    print(f"\nPeso total utilizado : {peso_total:.2f} / {capacidade}")
    print(f"Valor total obtido   : {valor_total:.2f}")
    print("=" * 60)


if __name__ == "__main__":
    # ----------------------------------------------------------------
    # EXEMPLO DE INSTANCIA DO PROBLEMA
    # (pode ser substituido por qualquer outro conjunto de itens)
    # ----------------------------------------------------------------
    itens_exemplo = [
        Item("Notebook", peso=3.0, valor=2000),
        Item("Camera", peso=1.5, valor=1500),
        Item("Livro", peso=1.0, valor=100),
        Item("Fone", peso=0.5, valor=300),
        Item("Tablet", peso=2.0, valor=1200),
        Item("Relogio", peso=0.3, valor=800),
        Item("Carregador", peso=0.4, valor=150),
        Item("Power Bank", peso=1.2, valor=500),
    ]

    capacidade_mochila = 5.0  # capacidade maxima em kg

    imprimir_resultado(itens_exemplo, capacidade_mochila)
