import collections


class Node:
    def __init__(self, question=None, answer=None):
        self.question = question 
        self.answer = answer     
        self.yes = None          
        self.no = None           

def build_tree():
    
    root = Node(question="Vive na água?")
    
    
    root.yes = Node(question="É mamífero?")
    root.no = Node(question="Tem asas?")
    
    
    root.yes.yes = Node(answer="Golfinho")
    root.yes.no = Node(answer="Tubarão")
    
    root.no.yes = Node(answer="Águia")
    root.no.no = Node(answer="Cachorro")
    
    return root


def dfs(node):
    if node is None:
        return
    
    valor = node.question if node.question else f"RESPOSTA: {node.answer}"
    print(f"[DFS Visita]: {valor}")
    
    dfs(node.yes)
    dfs(node.no)


def bfs(root):
    if root is None:
        return
    
    queue = collections.deque([root])
    while queue:
        node = queue.popleft()
        valor = node.question if node.question else f"RESPOSTA: {node.answer}"
        print(f"[BFS Visita]: {valor}")
        
        if node.yes:
            queue.append(node.yes)
        if node.no:
            queue.append(node.no)


def play_game(node):
    if node.answer:
        print(f"\n>>> Você pensou em: {node.answer}! <<<")
        return

    escolha = input(f"{node.question} (s/n): ").strip().lower()
    
    if escolha == 's':
        play_game(node.yes)
    else:
        play_game(node.no)

# Execução Principal 
if __name__ == "__main__":
    arvore_akinator = build_tree()
    
    print("=== ORDEM DE VISITA DFS (Profundidade) ===")
    dfs(arvore_akinator)
    
    print("\n=== ORDEM DE VISITA BFS (Largura) ===")
    bfs(arvore_akinator)
    
    print("\n=== INICIANDO JOGO DE ADIVINHAÇÃO ===")
    play_game(arvore_akinator)