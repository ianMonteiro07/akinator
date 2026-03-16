# Mini Akinator - Árvore de Decisão em Python

Projeto desenvolvido para a disciplina de Estrutura de Dados. O sistema utiliza uma árvore binária para simular um jogo de adivinhação, explorando algoritmos de busca BFS e DFS.

## Funcionalidades
- Construção de Árvore de Decisão.
- Percorrimento em Profundidade (DFS).
- Percorrimento em Largura (BFS).
- Jogo interativo no terminal.

##  Análise Comparativa (Parte 5)

### 1. Qual algoritmo encontra uma resposta mais rapidamente?
O DFS é mais rápido para encontrar a resposta final (nós folha) em árvores de decisão, pois ele explora um caminho completo até o fim antes de retroceder.

### 2. Qual consome mais memória?
O BFSconsome mais memória, pois precisa manter todos os nós de um nível na fila (Queue) antes de passar para o próximo nível.

### 3. Preferências de uso:
- BFS: quando o objetivo está perto da raiz ou para encontrar o caminho mais curto.
- DFS: para explorar todas as possibilidades de um caminho ou quando a árvore é muito larga e a memória é limitada.
