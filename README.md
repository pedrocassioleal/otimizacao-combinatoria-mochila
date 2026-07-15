# Problema da Mochila 0/1 — Heurística Gulosa

## Identificação do aluno
Nome completo: **\<SEU NOME COMPLETO AQUI\>**

Disciplina: Tópicos Especiais em Computação — 2026.1
Professor: João Paulo — IFPI Campus Picos

---

## Introdução

O problema escolhido para este trabalho foi o **Problema da Mochila 0/1**
(*0/1 Knapsack Problem*), um dos problemas clássicos da Otimização
Combinatória.

Nesse problema, dispõe-se de uma mochila com capacidade máxima de peso
limitada e de um conjunto de itens, cada um com um peso e um valor
associados. O objetivo é selecionar o subconjunto de itens que maximize o
valor total transportado, sem que a soma dos pesos ultrapasse a capacidade
da mochila. Cada item só pode ser utilizado inteiramente (escolhido) ou
não ser utilizado — daí o nome "0/1", diferente da variante fracionária,
em que seria possível levar frações de um item.

O Problema da Mochila é classificado como **NP-difícil**, ou seja, não se
conhece um algoritmo capaz de resolvê-lo de forma exata em tempo
polinomial para todas as instâncias. Métodos exatos, como programação
dinâmica ou *branch and bound*, garantem a solução ótima, mas seu custo
computacional cresce rapidamente com o número de itens e com a capacidade
da mochila, tornando-se inviável para instâncias grandes.

Por esse motivo, a estratégia algorítmica escolhida foi uma **heurística
gulosa (greedy)**. Uma heurística é um método que busca uma solução boa
(não necessariamente ótima) em tempo computacional reduzido, sendo
especialmente útil quando o tamanho do problema inviabiliza o uso de
métodos exatos. A heurística gulosa toma, a cada passo, a decisão que
parece localmente mais vantajosa, sem reconsiderar escolhas já feitas.

A complexidade da heurística implementada é **O(n log n)**, dominada pela
etapa de ordenação dos itens, sendo n o número de itens do problema —
muito mais eficiente do que a complexidade exponencial de uma busca
exaustiva.

---

## Desenvolvimento

### Dados do problema

- **Capacidade da mochila (W):** definida no início da execução (no
  exemplo implementado, W = 5.0 kg).
- **Itens:** cada item possui um nome, um peso (w_i) e um valor (v_i).
  No exemplo do código, foram utilizados 8 itens fictícios (notebook,
  câmera, livro, fone, tablet, relógio, carregador e power bank), mas o
  código funciona para qualquer conjunto de itens fornecido.

### Variáveis de decisão

x_i ∈ {0, 1}, para i = 1, ..., n

em que x_i = 1 se o item i for selecionado para a mochila, e x_i = 0 caso
contrário.

### Função objetivo

Maximizar:

    soma( v_i * x_i ),  para i = 1 até n

em que v_i é o valor do item i.

### Restrições

    soma( w_i * x_i ) <= W,  para i = 1 até n

em que w_i é o peso do item i e W é a capacidade máxima da mochila.

### Linguagem de programação e bibliotecas

- **Linguagem:** Python 3
- **Bibliotecas:** apenas a biblioteca padrão do Python (`dataclasses`),
  sem dependências externas.

### Detalhes da implementação da heurística

O algoritmo guloso implementado segue os seguintes passos:

1. Para cada item, calcula-se a razão valor/peso (v_i / w_i), que
   representa o quanto de valor o item oferece por unidade de peso.
2. Os itens são ordenados de forma decrescente segundo essa razão.
3. Percorre-se a lista ordenada, adicionando cada item à mochila sempre
   que ele couber no espaço (peso) restante disponível.
4. Itens que não cabem são descartados (não há fracionamento, pois o
   problema é 0/1).

Essa estratégia prioriza os itens mais "eficientes" (maior valor por
unidade de peso), o que tende a gerar boas soluções na prática, embora
sem garantia de otimalidade.

### Instruções de execução

1. Ter o Python 3 instalado (não é necessário instalar nenhuma
   biblioteca adicional).
2. Executar o script pelo terminal:

```bash
python3 mochila_gulosa.py
```

3. O programa exibirá no terminal:
   - A lista de itens disponíveis e suas razões valor/peso;
   - Os itens escolhidos pela heurística;
   - O peso total utilizado e o valor total obtido.

Para testar outras instâncias do problema, basta alterar a lista
`itens_exemplo` e a variável `capacidade_mochila` no final do arquivo
`mochila_gulosa.py`.

---

## Conclusão

A implementação da heurística gulosa para o Problema da Mochila 0/1
mostrou-se simples e eficiente, apresentando uma solução de boa qualidade
em tempo de execução muito baixo (complexidade O(n log n)).

Com o conjunto de itens de exemplo (capacidade de 5 kg), o algoritmo
selecionou o relógio, a câmera e o notebook, totalizando 4,80 kg de peso
utilizado e um valor total de 4300, deixando pouquíssima capacidade
ociosa na mochila.

A principal dificuldade encontrada foi compreender que a solução gulosa
não garante otimalidade: em alguns casos, poderia existir uma combinação
de itens com valor total maior dentro da mesma capacidade, mas que a
heurística não é capaz de encontrar, pois toma decisões locais sem
reavaliação futura. Ainda assim, para aplicações práticas em que o tempo
de resposta é crítico ou o número de itens é muito grande, a heurística
gulosa se mostra uma alternativa viável e vantajosa em relação aos
métodos exatos.

Como consideração final, destaca-se que a heurística implementada poderia
ser combinada futuramente com métodos exatos (como programação dinâmica)
para instâncias menores, ou com metaheurísticas (como algoritmos
genéticos) para buscar soluções ainda melhores em instâncias maiores,
mantendo um equilíbrio entre qualidade da solução e tempo computacional.

---

## Referências

- CORMEN, T. H. et al. *Introduction to Algorithms*. 3. ed. Cambridge:
  MIT Press, 2009.
- MARTELLO, S.; TOTH, P. *Knapsack Problems: Algorithms and Computer
  Implementations*. Chichester: John Wiley & Sons, 1990.
- GOLDBARG, M. C.; LUNA, H. P. L. *Otimização Combinatória e
  Programação Linear: Modelos e Algoritmos*. Rio de Janeiro: Elsevier,
  2005.
