# Calculadora IMC

Aplicacao de terminal em Python para calcular IMC e salvar historico de registros em SQLite.

## Como executar

```powershell
python main.py
```

O banco de dados sera criado automaticamente em:

```text
data/imc_registros.db
```

## Persistencia de dados

Este projeto usa SQLite, que ja vem na biblioteca padrao do Python. Ele e uma boa escolha para este caso porque:

- nao precisa instalar nem configurar servidor de banco;
- salva os registros antigos em um arquivo local;
- e simples de versionar no projeto sem depender de infraestrutura externa.

## Gerar executavel localmente

Instale as dependencias de build:

```powershell
python -m pip install -r requirements-dev.txt
```

Gere o executavel:

```powershell
pyinstaller --onefile --name CalculadoraIMC main.py
```

O arquivo final ficara em:

```text
dist/CalculadoraIMC.exe
```

## Jenkins

O arquivo `Jenkinsfile` contem um pipeline simples para instalar o PyInstaller e gerar o executavel.
