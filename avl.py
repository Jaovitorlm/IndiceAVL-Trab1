# avl.py - Árvore AVL para o índice remissivo

from no import No


class ArvoreAVL:
    def __init__(self):
        self.raiz = None
        self.total_rotacoes = 0
        self.total_palavras = 0
        self.palavras_descartadas = 0

    # --- funções auxiliares ---

    def _altura(self, no):
        if no is None:
            return 0
        return no.altura

    def _atualizar_altura(self, no):
        no.altura = 1 + max(self._altura(no.esquerda), self._altura(no.direita))

    def _fator_balanceamento(self, no):
        if no is None:
            return 0
        return self._altura(no.esquerda) - self._altura(no.direita)

    # --- rotações ---

    def _rotacao_direita(self, z):
        y = z.esquerda
        t3 = y.direita

        # faz a rotação
        y.direita = z
        z.esquerda = t3

        self._atualizar_altura(z)
        self._atualizar_altura(y)

        self.total_rotacoes += 1
        return y

    def _rotacao_esquerda(self, z):
        y = z.direita
        t2 = y.esquerda

        # faz a rotação
        y.esquerda = z
        z.direita = t2

        self._atualizar_altura(z)
        self._atualizar_altura(y)

        self.total_rotacoes += 1
        return y

    def _balancear(self, no):
        fb = self._fator_balanceamento(no)

        # caso esquerda-esquerda
        if fb > 1 and self._fator_balanceamento(no.esquerda) >= 0:
            return self._rotacao_direita(no)

        # caso esquerda-direita
        if fb > 1 and self._fator_balanceamento(no.esquerda) < 0:
            no.esquerda = self._rotacao_esquerda(no.esquerda)
            return self._rotacao_direita(no)

        # caso direita-direita
        if fb < -1 and self._fator_balanceamento(no.direita) <= 0:
            return self._rotacao_esquerda(no)

        # caso direita-esquerda
        if fb < -1 and self._fator_balanceamento(no.direita) > 0:
            no.direita = self._rotacao_direita(no.direita)
            return self._rotacao_esquerda(no)

        return no

    # --- inserção ---

    def inserir(self, palavra, linha):
        self.total_palavras += 1
        self.raiz = self._inserir_recursivo(self.raiz, palavra, linha)

    def _inserir_recursivo(self, no, palavra, linha):
        if no is None:
            return No(palavra, linha)

        if palavra < no.palavra:
            no.esquerda = self._inserir_recursivo(no.esquerda, palavra, linha)
        elif palavra > no.palavra:
            no.direita = self._inserir_recursivo(no.direita, palavra, linha)
        else:
            # palavra ja existe, tenta adicionar a linha
            if linha in no.linhas:
                self.palavras_descartadas += 1
            else:
                no.adicionar_linha(linha)
            return no

        self._atualizar_altura(no)
        return self._balancear(no)

    # --- busca ---

    def buscar(self, palavra):
        return self._buscar_recursivo(self.raiz, palavra)

    def _buscar_recursivo(self, no, palavra):
        if no is None:
            return None
        if palavra < no.palavra:
            return self._buscar_recursivo(no.esquerda, palavra)
        elif palavra > no.palavra:
            return self._buscar_recursivo(no.direita, palavra)
        else:
            return no

    # --- remoção ---

    def remover(self, palavra, linha):
        # primeiro verifica se a palavra existe
        no_encontrado = self.buscar(palavra)
        if no_encontrado is None:
            return False

        if linha not in no_encontrado.linhas:
            return False

        # se tem mais de uma linha, so remove a linha
        if len(no_encontrado.linhas) > 1:
            no_encontrado.remover_linha(linha)
            return True

        # se é a ultima linha, remove o nó inteiro
        self.raiz = self._remover_no(self.raiz, palavra)
        return True

    def _remover_no(self, no, palavra):
        if no is None:
            return None

        if palavra < no.palavra:
            no.esquerda = self._remover_no(no.esquerda, palavra)
        elif palavra > no.palavra:
            no.direita = self._remover_no(no.direita, palavra)
        else:
            # achou o nó pra remover
            if no.esquerda is None:
                return no.direita
            elif no.direita is None:
                return no.esquerda

            # tem dois filhos: pega o sucessor (menor da direita)
            sucessor = self._menor_no(no.direita)
            no.palavra = sucessor.palavra
            no.linhas = sucessor.linhas
            no.direita = self._remover_no(no.direita, sucessor.palavra)

        self._atualizar_altura(no)
        return self._balancear(no)

    def _menor_no(self, no):
        atual = no
        while atual.esquerda is not None:
            atual = atual.esquerda
        return atual

    # --- busca por prefixo ---

    def buscar_por_prefixo(self, prefixo):
        resultado = []
        self._buscar_prefixo_recursivo(self.raiz, prefixo, resultado)
        return resultado

    def _buscar_prefixo_recursivo(self, no, prefixo, resultado):
        if no is None:
            return

        # busca na esquerda se pode ter palavras com esse prefixo
        if no.palavra >= prefixo:
            self._buscar_prefixo_recursivo(no.esquerda, prefixo, resultado)

        # verifica se a palavra começa com o prefixo
        if no.palavra.startswith(prefixo):
            resultado.append(no.palavra)

        # busca na direita tambem
        if no.palavra < prefixo + chr(0x10FFFF):
            self._buscar_prefixo_recursivo(no.direita, prefixo, resultado)

    # --- medidor de equilibrio ---

    def _contar_nos(self, no):
        if no is None:
            return 0
        return 1 + self._contar_nos(no.esquerda) + self._contar_nos(no.direita)

    def medidor_equilibrio(self, palavra):
        no_encontrado = self.buscar(palavra)

        if no_encontrado is None:
            return -1

        # calcula ME = nos da esquerda - nos da direita
        nos_esquerda = self._contar_nos(no_encontrado.esquerda)
        nos_direita = self._contar_nos(no_encontrado.direita)
        me = nos_esquerda - nos_direita

        if me == 0:
            return 0
        else:
            print(f"  Medidor de Equilíbrio (ME) = {me}")
            return 1

    # --- palavra mais frequente ---

    def palavra_mais_frequente(self):
        resultado = {"palavra": None, "linhas": []}
        self._mais_frequente_recursivo(self.raiz, resultado)
        return resultado["palavra"], resultado["linhas"]

    def _mais_frequente_recursivo(self, no, resultado):
        if no is None:
            return
        self._mais_frequente_recursivo(no.esquerda, resultado)
        if len(no.linhas) > len(resultado["linhas"]):
            resultado["palavra"] = no.palavra
            resultado["linhas"] = no.linhas
        self._mais_frequente_recursivo(no.direita, resultado)

    # --- imprimir e salvar o indice ---

    def obter_indice(self):
        resultado = []
        self._em_ordem(self.raiz, resultado)
        return resultado

    def _em_ordem(self, no, resultado):
        if no is None:
            return
        self._em_ordem(no.esquerda, resultado)
        resultado.append(str(no))
        self._em_ordem(no.direita, resultado)

    def contar_palavras_distintas(self):
        return self._contar_nos(self.raiz)

    def imprimir_indice(self):
        print("\nIndice:")
        indice = self.obter_indice()
        for entrada in indice:
            print(entrada)

    def salvar_indice(self, nome_arquivo, tempo_construcao):
        indice = self.obter_indice()
        distintas = self.contar_palavras_distintas()

        with open(nome_arquivo, "w", encoding="utf-8") as f:
            for entrada in indice:
                f.write(entrada + "\n")

            f.write(f"\nTotal de palavras: {self.total_palavras}\n")
            f.write(f"Palavras distintas: {distintas}\n")
            f.write(f"Palavras descartadas: {self.palavras_descartadas}\n")
            f.write(f"Tempo de construcao: {tempo_construcao:.4f}s\n")
            f.write(f"Rotacoes: {self.total_rotacoes}\n")
