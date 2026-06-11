# 🍎 Redução de Dimensionalidade em Imagens: Cinza e Binário (Sem Bibliotecas)

> **A Ordem Subjuga o Caos Digital.** Este projeto demonstra a redução de dimensionalidade de imagens através da conversão para tons de cinza e binarização, implementada de forma **puramente manual** em Python, sem o uso de bibliotecas de processamento de imagem de alto nível (como OpenCV ou PIL) para as transformações centrais. A máquina é o motor bruto, mas a lógica é humana.

---

## 🎯 Objetivos do Projeto

1.  **Implementação Artesanal:** Desenvolver algoritmos de conversão de imagem RGB para tons de cinza e de tons de cinza para binário, iterando diretamente sobre os pixels da imagem.
2.  **Compreensão Fundamental:** Reforçar os princípios matemáticos e computacionais por trás da manipulação de cores e intensidade de pixels.
3.  **Documentação Cirúrgica:** Apresentar o processo de forma clara e estruturada, justificando cada etapa técnica e a escolha da metodologia.

---

## 🛠️ Stack Tecnológico

| Componente | Escolha Técnica | Justificativa Arquitetural |
|:---|:---|:---|
| **Linguagem** | Python | Flexibilidade e vasta comunidade para manipulação de dados e arrays (NumPy). |
| **Manipulação de Arrays** | NumPy | Essencial para operações eficientes em matrizes de pixels, simulando o comportamento de baixo nível. |
| **Carregamento/Exibição** | Matplotlib | Utilizado apenas para carregar a imagem inicial e salvar/exibir os resultados finais, sem realizar as transformações de cor. |

---

## 🧠 Metodologia: A Desconstrução da Cor

A essência deste desafio reside em desmistificar as operações de processamento de imagem, implementando-as a partir de seus fundamentos matemáticos.

### 1. Conversão para Tons de Cinza (Grayscale)

A imagem colorida (RGB) é uma matriz tridimensional (altura x largura x 3 canais). Para converter um pixel colorido em um tom de cinza, aplicamos a fórmula de luminância, que pondera a contribuição de cada canal de cor (Vermelho, Verde, Azul) para a percepção humana de brilho. Esta abordagem é superior a uma simples média, pois reflete melhor a sensibilidade do olho humano a diferentes cores.

**Fórmula de Luminância (ITU-R BT.601):**

$Y = 0.299 \times R + 0.587 \times G + 0.114 \times B$

Onde $R, G, B$ são os valores dos canais de cor do pixel. O resultado $Y$ é o valor de intensidade do pixel em tons de cinza.

### 2. Binarização (Preto e Branco)

Após obter a imagem em tons de cinza, a binarização a transforma em uma imagem com apenas duas cores: preto e branco. Isso é feito aplicando um **limiar (threshold)**. Cada pixel da imagem em tons de cinza é comparado a este limiar:

-   Se o valor do pixel for **maior ou igual** ao limiar, ele se torna branco (valor 255).
-   Se o valor do pixel for **menor** que o limiar, ele se torna preto (valor 0).

Neste projeto, um limiar de `150` foi empiricamente ajustado para a imagem da maçã, buscando um contraste adequado entre o objeto e o fundo.

---

## 🚀 Como Executar (Reproducibilidade)

Para replicar a execução e auditar o código:

1.  **Pré-requisitos:** Certifique-se de ter Python 3 e as bibliotecas `numpy` e `matplotlib` instaladas.
    ```bash
    pip install numpy matplotlib
    ```
2.  **Download:** Baixe o arquivo `image_processor.py` e a imagem `Red_Apple.jpg` deste repositório.
3.  **Estrutura de Pastas:** Coloque a imagem `Red_Apple.jpg` na pasta `upload` dentro do diretório onde o script `image_processor.py` está localizado. Crie também uma pasta `output_images` no mesmo diretório.
    ```
    . (diretório raiz do projeto)
    ├── image_processor.py
    ├── upload/
    │   └── Red_Apple.jpg
    └── output_images/  (será criada pelo script)
    ```
4.  **Execução:** Abra um terminal no diretório raiz do projeto e execute o script:
    ```bash
    python3 image_processor.py
    ```

O script irá gerar e salvar as imagens `gray_apple.jpg`, `binary_apple.jpg` e `comparison.png` (uma visualização lado a lado) na pasta `output_images`.

---

## 📊 Resultados Visuais

![Comparação das Imagens Processadas](./output_images/comparison.png)

*Figura 1: Imagem original (RGB), convertida para tons de cinza e binarizada (preto e branco).*
