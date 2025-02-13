# Development Notes

Aqui vou relatando o que fiz ao longo do projeto.


## a4246dd: Setup DVC remote

Como já configurei o remote, vou importar as URLs mas ainda sem baixar.

```bash
$ dvc import-url "http://qwone.com/~jason/20Newsgroups/20news-19997.tar.gz" data/raw/20news-19997.tar.gz

$ dvc import-url "http://qwone.com/~jason/20Newsgroups/20news-bydate.tar.gz" data/raw/20news-bydate.tar.gz

$ dvc import-url "http://qwone.com/~jason/20Newsgroups/20news-18828.tar.gz" data/raw/20news-18828.tar.gz
```

## 8aed0a8: Add data for 20 Newsgroups datasets (`dvc import-url`)

Estou também configurando o Hydra.
