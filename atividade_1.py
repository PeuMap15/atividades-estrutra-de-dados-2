# atividade_1.py
# Autor: [Seu Nome]
# Objetivo: Construir árvores de expressões matemáticas fixas e randômicas
# Linguagem: Python
# Biblioteca: graphviz (para visualização)

import random
from graphviz import Digraph


# -------------------------------
# Definição da Estrutura da Árvore
# -------------------------------
class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value  # operador ou operando
        self.left = left    # filho esquerdo
        self.right = right  # filho direito


# -------------------------------
# Visualização com Graphviz
# -------------------------------
def visualize_tree(node, filename="tree"):
    dot = Digraph()
    
    def add_nodes_edges(node):
        if node:
            dot.node(str(id(node)), str(node.value))
            if node.left:
                dot.edge(str(id(node)), str(id(node.left)))
                add_nodes_edges(node.left)
            if node.right:
                dot.edge(str(id(node)), str(id(node.right)))
                add_nodes_edges(node.right)
    
    add_nodes_edges(node)
    dot.render(filename, format="png", cleanup=True)
    print(f"Árvore gerada: {filename}.png")


# -------------------------------
# Árvore com Valores Fixos
# -------------------------------
def build_fixed_tree():
    # Expressão: (((7 + 3) * (5 - 2)) / (10 * 20))
    left_subtree = Node("*", Node("+", Node(7), Node(3)), Node("-", Node(5), Node(2)))
    right_subtree = Node("*", Node(10), Node(20))
    root = Node("/", left_subtree, right_subtree)
    return root


# -------------------------------
# Árvore com Valores Randômicos
# -------------------------------
def build_random_tree():
    operators = ["+", "-", "*", "/"]
    # gerar pelo menos 3 operandos
    nums = [random.randint(1, 20) for _ in range(3)]
    # montar uma expressão simples como ((a op b) op c)
    left = Node(random.choice(operators), Node(nums[0]), Node(nums[1]))
    root = Node(random.choice(operators), left, Node(nums[2]))
    return root


# -------------------------------
# Execução Principal
# -------------------------------
if __name__ == "__main__":
    # Árvore fixa
    print("Gerando árvore fixa...")
    fixed_tree = build_fixed_tree()
    visualize_tree(fixed_tree, "arvore_fixa")

    # Árvore randômica
    print("Gerando árvore randômica...")
    random_tree = build_random_tree()
    visualize_tree(random_tree, "arvore_randomica")
