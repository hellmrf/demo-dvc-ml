# 📰 Classificação de Texto com SequenceTransformer e DVC

## 📌 Descrição

Este projeto utiliza **Machine Learning** para **classificação de textos no dataset 20 Newsgroups**. O objetivo é treinar, testar e validar diferentes modelos de classificação de texto, utilizando **DVC (Data Version Control)** para o gerenciamento dos experimentos.

## 📚 Conjunto de Dados

O conjunto de dados utilizado é o [**20 Newsgroups**](http://qwone.com/~jason/20Newsgroups/), um corpus amplamente utilizado em **classificação de texto**. Ele contém aproximadamente **20.000 documentos de fóruns de discussão**, divididos em **20 categorias**:

- `comp.graphics` - Gráficos de computador, design gráfico e tecnologias relacionadas.
- `comp.os.ms-windows.misc` - Discussões gerais sobre o sistema operacional Windows.
- `comp.sys.ibm.pc.hardware` - Hardware de computadores IBM PC.
- `comp.sys.mac.hardware` - Hardware de computadores Apple Macintosh.
- `comp.windows.x` - Sistema de janelas X (X Window System).
- `rec.autos` - Automóveis, manutenção e performance de veículos.
- `rec.motorcycles` - Motocicletas, manutenção e pilotagem.
- `rec.sport.baseball` - Discussões sobre beisebol.
- `rec.sport.hockey` - Discussões sobre hóquei no gelo.
- `sci.crypt` - Criptografia, segurança e proteção de dados.
- `sci.electronics` - Eletrônica, circuitos e componentes eletrônicos.
- `sci.med` - Medicina, saúde e pesquisas médicas.
- `sci.space` - Exploração espacial, astronomia e ciência espacial.
- `misc.forsale` - Compra e venda de produtos variados.
- `talk.politics.misc` - Discussões políticas gerais.
- `talk.politics.guns` - Discussões sobre armas e regulamentação.
- `talk.politics.mideast` - Política do Oriente Médio.
- `talk.religion.misc` - Religião e espiritualidade em geral.
- `alt.atheism` - Ateísmo e discussões filosóficas relacionadas.
- `soc.religion.christian` - Cristianismo e teologia cristã.

O dataset está disponível em diferentes versões, sendo a mais utilizada a **20news-bydate**, que já está dividida em conjuntos de **treino (60%)** e **teste (40%)**, sem duplicatas e sem informações explícitas de identificação de grupos de discussão.

## 📊 Modelos e Abordagens

Serão testados diversos modelos de **classificação de texto**, incluindo:

- **Naïve Bayes**
- **Regressão Logística**
- **Support Vector Machines (SVM)**
- **Redes Neurais** (`MLPClassifier`)
- **Modelos baseados em Transformers** (`BERT`, `DistilBERT`, `RoBERTa`)

O objetivo é comparar o desempenho desses modelos na **classificação de textos**, verificando qual deles oferece os melhores resultados.

### 📈 Métricas de Avaliação

Para comparar os modelos, utilizaremos:

- **Acurácia**
- **Precisão**
- **Recall**
- **F1-Score**
- **Matriz de Confusão**
- **Curva ROC e AUC** (quando aplicável)

## 🛠 Instalação

Você precisará ter apenas o gerenciador [`uv`](https://docs.astral.sh/uv/getting-started/installation/) e o `git`.

1️⃣ Clone o repositório e instale as dependências:
```bash
git clone https://github.com/hellmrf/demo-dvc-ml.git
cd demo-dvc-ml
uv sync  # (opcional)
```

2️⃣ Após isso, você pode executar o script principal com o seguinte comando:
```bash
uv run train
```

> Caso `uv sync` não tenha sido executado, `uv run` o executará automaticamente, criando um ambiente virtual e instalando as dependências necessárias em `.venv/`.

## Update DVC remote

Use uma variável de ambiente com a [Connection String](https://learn.microsoft.com/pt-br/azure/storage/common/storage-account-keys-manage?tabs=azure-portal#view-account-access-keys) do Azure Storage para atualizar o remote do DVC:
```bash
export AZURE_STORAGE_CONNECTION_STRING='mysecret'
```

Ou adicione a variável com o `dvc remote modify`:
```bash
dvc remote modify --local azure connection_string $AZURE_STORAGE_CONNECTION_STRING
```

## 📌 Conclusão

Este projeto demonstra como utilizar **Machine Learning** e **DVC** para resolver um problema real de **classificação de textos**. A utilização do **DVC** permite melhor gerenciamento de experimentos, garantindo **reprodutibilidade** e **versionamento de dados e modelos**.

## 🖋️ Autor

Desenvolvido por Heliton Martins ([@hellmrf](https://github.com/hellmrf)), entre em contato!

## Outros Datasets Públicos

- [OpenML](https://www.openml.org/search?type=data&sort=runs&status=active)
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/index.php)
- [Google Dataset Search](https://datasetsearch.research.google.com/)
- [TensorFlow Datasets](https://www.tensorflow.org/datasets?hl=pt-br)
- [Scikit-learn Datasets](https://scikit-learn.org/stable/datasets/index.html)
