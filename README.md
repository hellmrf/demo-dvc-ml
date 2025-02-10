# 🏞️ Classificação de Imagens com CIFAR-10 usando Scikit-learn, TensorFlow e DVC

## 📌 Descrição

Este projeto utiliza **Machine Learning** para **classificar imagens do dataset CIFAR-10**. O objetivo é treinar, testar e validar diferentes modelos de classificação para encontrar o mais eficaz, utilizando **DVC (Data Version Control)** para o gerenciamento dos experimentos.

## 📚 Conjunto de Dados
O conjunto de dados utilizado é o [**CIFAR-10**](https://www.cs.toronto.edu/~kriz/cifar.html), que contém **60.000 imagens 32x32 coloridas** divididas em **10 classes**:

- ✈️ **Airplane** (Avião)
- 🚗 **Automobile** (Carro)
- 🐦 **Bird** (Pássaro)
- 🐱 **Cat** (Gato)
- 🦌 **Deer** (Cervo)
- 🐶 **Dog** (Cachorro)
- 🐸 **Frog** (Sapo)
- 🐎 **Horse** (Cavalo)
- 🚢 **Ship** (Navio)
- 🚚 **Truck** (Caminhão)

Cada classe contém **6.000 imagens**, totalizando **60.000** amostras, sendo **50.000 para treino** e **10.000 para teste**.

## 📊 Modelos e Abordagens

Serão testados diversos modelos de classificação, incluindo:

- **Regressão Logística**
- **K-Nearest Neighbors (KNN)**
- **Árvore de Decisão**
- **Random Forest**
- **Gradient Boosting**
- **Support Vector Machine (SVM)**
- **Redes Neurais Simples (`MLPClassifier`)**

O objetivo é comparar o desempenho desses modelos na **classificação de imagens**, verificando qual deles oferece os melhores resultados.

### 📈 Métricas de Avaliação

Para comparar os modelos, utilizaremos:

- **Acurácia**
- **Precisão**
- **Recall**
- **F1-Score**
- **Matriz de Confusão**
- **Curva ROC e AUC**
- **Importância das Características (se aplicável)**

## 🛠 Instalação

Você precisará ter apenas o gerenciador [`uv`](https://docs.astral.sh/uv/getting-started/installation/) e o `git`.

1️⃣ Clone o repositório e instale as dependências:
```bash
git clone https://github.com/hellmrf/cifar10-ml-dvc.git
cd cifar10-ml-dvc
uv sync  # (opcional)
```

2️⃣ Após isso, você pode executar o script principal com o seguinte comando:
```bash
uv run cifar
```

> Caso `uv sync` não tenha sido executado, `uv run` o executará automaticamente, criando um ambiente virtual e instalando as dependências necessárias em `.venv/`.

## 📌 Conclusão

Este projeto demonstra como utilizar **Machine Learning** e **DVC** para resolver um problema real de **classificação de imagens**. A utilização do **DVC** permite melhor gerenciamento de experimentos, garantindo **reprodutibilidade** e **versionamento de dados e modelos**.

## 🖋️ Autor

Desenvolvido por Heliton Martins ([@hellmrf](https://github.com/hellmrf)), entre em contato!

## Outros Datasets Públicos

- [OpenML](https://www.openml.org/search?type=data&sort=runs&status=active)
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/index.php)
- [Google Dataset Search](https://datasetsearch.research.google.com/)
- [TensorFlow Datasets](https://www.tensorflow.org/datasets?hl=pt-br)
- [Scikit-learn Datasets](https://scikit-learn.org/stable/datasets/index.html)
