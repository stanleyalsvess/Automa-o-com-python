# Automação com Python

Projeto de automação de login no site de demonstração da Hashtag Treinamentos
e leitura de uma planilha CSV de produtos.

## Requisitos

- Python 3.10 ou superior
- Google Chrome (ou outro navegador configurado como padrão)

Instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

## Preparação

Defina as credenciais no terminal antes de iniciar. Não coloque senhas no
código nem em arquivos versionados:

```powershell
$env:AUTOMACAO_EMAIL = "seu-email"
$env:AUTOMACAO_SENHA = "sua-senha"
```

Coloque `produtos.csv` na mesma pasta de `automacao.py` ou defina outro
caminho:

```powershell
$env:PRODUTOS_CSV = "C:\caminho\para\produtos.csv"
```

O arquivo deve ser um CSV com cabeçalho. Para iniciar:

```powershell
python automacao.py
```

## Limitações atuais

O script valida e lê o CSV, abre o site de demonstração e envia o login.
A posição do campo de e-mail (`807, 365`) depende da resolução e do layout da
tela. O preenchimento e o cadastro dos produtos ainda não foram implementados;
para isso, é necessário definir os campos da página e as colunas da planilha.

O PyAutoGUI ativa a proteção de emergência: mova o mouse para o canto superior
esquerdo da tela para interromper a automação.
