# main.py - Programa principal

import time
import string
from avl import ArvoreAVL


def carregar_texto(nome_arquivo):
    arvore = ArvoreAVL()
    pontuacao = string.punctuation + "—–""''«»…"

    inicio = time.time()

    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        numero_linha = 0
        for linha in arquivo:
            linha = linha.strip()
            if not linha:
                continue
            numero_linha += 1

            # tira a pontuação
            linha_limpa = linha
            for c in pontuacao:
                linha_limpa = linha_limpa.replace(c, " ")
            linha_limpa = linha_limpa.lower()

            for palavra in linha_limpa.split():
                if palavra and not palavra.isdigit():
                    arvore.inserir(palavra, numero_linha)

    fim = time.time()
    return arvore, fim - inicio


# carrega o texto
arvore, tempo = carregar_texto("texto_origem.txt")

print("Indice construido!")
print(f"Total de palavras: {arvore.total_palavras}")
print(f"Palavras distintas: {arvore.contar_palavras_distintas()}")
print(f"Palavras descartadas: {arvore.palavras_descartadas}")
print(f"Tempo: {tempo:.4f}s")
print(f"Rotacoes: {arvore.total_rotacoes}")

# menu
while True:
    print("\n--- Menu ---")
    print("1 - Ver indice")
    print("2 - Buscar palavra")
    print("3 - Buscar por prefixo")
    print("4 - Remover linha")
    print("5 - Palavra mais frequente")
    print("6 - Salvar indice")
    print("0 - Sair")
    op = input("Opcao: ")

    if op == "1":
        arvore.imprimir_indice()

    elif op == "2":
        p = input("Palavra: ").lower()
        no = arvore.buscar(p)
        if no:
            print(f"Encontrada nas linhas: {sorted(no.linhas)}")
        else:
            print("Palavra nao encontrada.")

        # medidor de equilibrio
        me = arvore.medidor_equilibrio(p)
        if me == -1:
            print("ME: palavra nao encontrada.")
        elif me == 0:
            print("ME: equilibrado (ME = 0).")
        else:
            print("ME: ha desequilibrio neste no.")

    elif op == "3":
        pref = input("Prefixo: ").lower()
        resultado = arvore.buscar_por_prefixo(pref)
        if resultado:
            print(f"Palavras encontradas: {resultado}")
        else:
            print("Nenhuma palavra com esse prefixo.")

    elif op == "4":
        p = input("Palavra: ").lower()
        no = arvore.buscar(p)
        if no is None:
            print("Palavra nao existe.")
        else:
            print(f"Linhas atuais: {sorted(no.linhas)}")
            linha = int(input("Linha para remover: "))
            if arvore.remover(p, linha):
                no2 = arvore.buscar(p)
                if no2:
                    print(f"Removido. Linhas restantes: {sorted(no2.linhas)}")
                else:
                    print("Era a ultima linha, palavra removida.")
            else:
                print("Nao foi possivel remover.")

    elif op == "5":
        p, linhas = arvore.palavra_mais_frequente()
        if p:
            print(f"Palavra mais frequente: '{p}' em {len(linhas)} linhas")
        else:
            print("Arvore vazia.")

    elif op == "6":
        arvore.salvar_indice("indice_remissivo.txt", tempo)
        print("Salvo em indice_remissivo.txt")

    elif op == "0":
        print("Saindo...")
        break
