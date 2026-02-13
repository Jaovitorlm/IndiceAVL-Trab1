# Índice Remissivo com Árvore AVL

Trabalho da disciplina de Estrutura de Dados II.

## Introdução

O objetivo desse projeto é criar um índice remissivo de um texto usando uma árvore AVL. Um índice remissivo é basicamente uma lista de palavras em ordem alfabética, mostrando em quais linhas do texto cada palavra aparece.

Pra resolver isso, usei uma árvore AVL, que é uma árvore binária de busca que se balanceia sozinha usando rotações. Isso faz com que a busca, inserção e remoção sejam rápidas.

Cada nó da árvore guarda uma palavra e uma lista com os números das linhas onde ela aparece.

## Como funciona o código

O projeto tem 3 arquivos Python:

- **no.py** - Tem a classe `No`, que é o nó da árvore. Guarda a palavra, as linhas, a altura e os filhos esquerdo e direito.

- **avl.py** - Tem a classe `ArvoreAVL` com as funções principais:
  - `inserir` - insere uma palavra e a linha onde aparece
  - `buscar` - busca uma palavra na árvore
  - `remover` - remove uma linha de uma palavra (se for a última linha, remove o nó)
  - `buscar_por_prefixo` - busca palavras que começam com um prefixo
  - `medidor_equilibrio` - calcula a diferença de nós entre a subárvore esquerda e direita
  - `palavra_mais_frequente` - acha a palavra que aparece em mais linhas
  - `imprimir_indice` - mostra o índice no terminal
  - `salvar_indice` - salva o índice num arquivo txt

- **main.py** - Abre o arquivo de texto, processa as palavras (tira pontuação, coloca em minúsculo) e insere na árvore. Tem um menu pra usar as funções.

## Exemplos de uso

Rodando `python main.py`:

```
Indice construido!
Total de palavras: 245
Palavras distintas: 130
Palavras descartadas: 12
Tempo: 0.0050s
Rotacoes: 80
```

Busca por palavra:
```
Palavra: casa
Encontrada nas linhas: [19, 36, 44]
ME: equilibrado (ME = 0).
```

Busca por prefixo:
```
Prefixo: com
Palavras encontradas: ['como', 'com', 'comprar']
```

## Como rodar

```
python main.py
```
