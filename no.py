# no.py - Classe do nó da árvore AVL

class No:
    def __init__(self, palavra, linha):
        self.palavra = palavra      # a palavra guardada
        self.linhas = [linha]       # linhas onde aparece
        self.altura = 1             # começa com altura 1
        self.esquerda = None
        self.direita = None

    def adicionar_linha(self, linha):
        # so adiciona se a linha ainda nao ta na lista
        if linha not in self.linhas:
            self.linhas.append(linha)

    def remover_linha(self, linha):
        # remove a linha e retorna True se ficou vazio
        if linha in self.linhas:
            self.linhas.remove(linha)
        return len(self.linhas) == 0

    def __str__(self):
        linhas_str = ",".join(str(l) for l in sorted(self.linhas))
        return f"{self.palavra} {linhas_str}"
