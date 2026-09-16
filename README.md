# Amazon Price Tracker com Selenium e Telegram

Automação em Python para acessar uma página de produto da **Amazon
Brasil**, capturar o preço atual e enviar uma notificação para o
Telegram quando o valor estiver abaixo de um limite definido.

## 📋 Sobre o projeto

Este projeto utiliza **Selenium** para automatizar o navegador e acessar
a página de um produto na Amazon.

O programa:

1.  Abre o Google Chrome automaticamente.
2.  Acessa a página do produto.
3.  Aguarda o carregamento da página.
4.  Captura a parte inteira e decimal do preço.
5.  Converte o preço para um número.
6.  Verifica se o preço está abaixo de **R\$ 100,00**.
7.  Caso esteja, envia um alerta para um chat do Telegram.
8.  Fecha o navegador.

O projeto pode servir como base para sistemas de **monitoramento de
preços e alertas automáticos**.

## 🛠️ Tecnologias utilizadas

-   [Python](https://www.python.org/)
-   [Selenium](https://www.selenium.dev/)
-   [WebDriver
    Manager](https://github.com/SergeyPirogov/webdriver_manager)
-   [Requests](https://requests.readthedocs.io/)
-   [Telegram Bot API](https://core.telegram.org/bots/api)
-   Google Chrome

## 📁 Estrutura do projeto

``` text
.
├── main.py
├── README.md
└── requirements.txt
```

> `main.py` representa o arquivo contendo o código principal. Você pode
> utilizar outro nome caso prefira.

## ⚙️ Pré-requisitos

Antes de executar o projeto, instale:

-   Python 3.9 ou superior
-   Google Chrome
-   Um bot do Telegram
-   Acesso à internet

## 📦 Instalação

Instale as dependências:

``` bash
pip install selenium webdriver-manager requests
```

Ou crie um arquivo `requirements.txt`:

``` text
selenium
webdriver-manager
requests
```

Depois execute:

``` bash
pip install -r requirements.txt
```

## 🤖 Configuração do Telegram

O projeto utiliza um bot do Telegram para enviar o alerta de preço.

No código, configure:

``` python
TOKEN = "SEU_TOKEN"
CHAT_ID = "SEU_CHAT_ID"
```

### Token

O `TOKEN` é fornecido pelo **BotFather** quando você cria um bot no
Telegram.

### Chat ID

O `CHAT_ID` identifica o chat que receberá a mensagem enviada pelo bot.

### ⚠️ Segurança

Não publique seu token real no GitHub ou em outro repositório público.

Em um projeto real, é recomendado utilizar variáveis de ambiente em vez
de deixar o token diretamente no código.

Por exemplo:

``` python
import os

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
```

## 🛒 Produto monitorado

Atualmente, o código monitora o seguinte produto:

``` text
https://www.amazon.com.br/Data-Science-Do-Zero-Fundamentais/dp/8550811769
```

O endereço está definido na variável:

``` python
url = "https://www.amazon.com.br/Data-Science-Do-Zero-Fundamentais/dp/8550811769"
```

Para monitorar outro produto, basta alterar essa URL para a página
desejada, observando que a estrutura HTML pode ser diferente entre
páginas.

## 💰 Limite de preço

O limite utilizado atualmente é:

``` python
if preco < 100:
```

Isso significa que uma mensagem será enviada somente quando o preço for
**menor que R\$ 100,00**.

Para alterar o limite, por exemplo para R\$ 80:

``` python
if preco < 80:
```

Uma melhoria possível seria transformar o limite em uma variável:

``` python
PRECO_LIMITE = 100

if preco < PRECO_LIMITE:
    ...
```

## 🔎 Captura do preço

O código localiza as partes inteira e decimal do preço utilizando
classes HTML:

``` python
inteiro = driver.find_element(
    By.CLASS_NAME,
    "a-price-whole"
).text

decimal = driver.find_element(
    By.CLASS_NAME,
    "a-price-fraction"
).text
```

Depois, remove os separadores e monta o valor:

``` python
inteiro = inteiro.replace(".", "").replace(",", "")

preco = float(f"{inteiro}.{decimal}")
```

Por exemplo:

``` text
Preço exibido: R$ 89,90

Inteiro: 89
Decimal: 90

Resultado:
89.90
```

O valor é então exibido no terminal:

``` text
Preço encontrado: R$ 89.90
```

## 📲 Envio do alerta

Quando o preço fica abaixo do limite, o programa cria uma mensagem:

``` text
🔥 Compre agora!

Preço encontrado: R$ 89.90
URL_DO_PRODUTO
```

A mensagem é enviada utilizando a API do Telegram:

``` python
telegram_url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

dados = {
    "chat_id": CHAT_ID,
    "text": mensagem
}

resposta = requests.post(
    telegram_url,
    data=dados
)
```

O código também verifica se a API retornou o status HTTP `200`:

``` python
if resposta.status_code == 200:
    print("Mensagem enviada para o Telegram!")
else:
    print("Erro ao enviar mensagem.")
```

## ▶️ Execução

Depois de configurar o Telegram, execute:

``` bash
python main.py
```

O Chrome será aberto automaticamente e a página do produto será
acessada.

Se o preço estiver abaixo de R\$ 100,00, o terminal exibirá:

``` text
Preço encontrado: R$ 89.90
Mensagem enviada para o Telegram!
```

Caso contrário:

``` text
Preço encontrado: R$ 129.90
Preço acima de R$ 100. Nenhuma mensagem enviada.
```

## 🔄 Fluxo do programa

``` text
┌──────────────────────┐
│ Iniciar programa     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Abrir Chrome         │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Acessar produto      │
│ na Amazon            │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Capturar preço       │
└──────────┬───────────┘
           │
           ▼
     ┌─────────────┐
     │ Preço < 100 │
     │    ?        │
     └──────┬──────┘
        Sim │ Não
            │
       ┌────┴──────────────┐
       ▼                   ▼
┌───────────────┐   ┌────────────────┐
│ Enviar alerta │   │ Não enviar     │
│ no Telegram   │   │ mensagem       │
└───────┬───────┘   └───────┬────────┘
        │                    │
        └─────────┬──────────┘
                  ▼
          ┌──────────────┐
          │ Fechar Chrome│
          └──────────────┘
```

## ⚠️ Possíveis problemas

### Alteração da página da Amazon

O código depende das classes:

``` text
a-price-whole
a-price-fraction
```

Se a estrutura HTML da página for alterada, os seletores podem deixar de
funcionar.

Além disso, diferentes páginas ou condições de venda podem apresentar o
preço de maneiras diferentes.

### `time.sleep(5)`

O código utiliza:

``` python
time.sleep(5)
```

Isso faz o programa esperar cinco segundos antes de procurar o preço.

Esse método é simples, mas não é a forma mais robusta de aguardar o
carregamento de elementos.

Uma implementação mais confiável pode utilizar `WebDriverWait` e
`expected_conditions` do Selenium.

### Produto indisponível

Se o produto estiver indisponível ou o preço não estiver presente na
página, o `find_element()` poderá gerar uma exceção.

Uma versão mais robusta deve tratar esse cenário com `try/except`.

### Bloqueios ou alterações de acesso

Sites de comércio eletrônico podem possuir mecanismos que dificultam
automações. O comportamento pode variar conforme a página, região,
sessão e mudanças no site.

Utilize a automação de acordo com os termos e regras aplicáveis ao
serviço automatizado.

## 🚀 Possíveis melhorias

### Monitorar vários produtos

Em vez de uma única URL:

``` python
url = "..."
```

pode-se trabalhar com uma lista:

``` python
produtos = [
    {
        "nome": "Produto 1",
        "url": "URL_DO_PRODUTO",
        "preco_limite": 100
    },
    {
        "nome": "Produto 2",
        "url": "URL_DO_PRODUTO",
        "preco_limite": 200
    }
]
```

### Criar uma função para consultar preços

Por exemplo:

``` python
def consultar_preco(url):
    # acessar página
    # capturar preço
    # retornar preço
    pass
```

Isso facilita a reutilização do código.

### Utilizar variáveis de ambiente

As credenciais do Telegram podem ser retiradas do código-fonte e
armazenadas em variáveis de ambiente.

### Adicionar tratamento de erros

O programa pode detectar situações como:

-   página não carregada;
-   produto indisponível;
-   preço não encontrado;
-   erro de conexão;
-   erro na API do Telegram.

### Executar automaticamente

O programa pode ser executado periodicamente utilizando ferramentas
como:

-   Task Scheduler no Windows;
-   cron no Linux;
-   GitHub Actions, quando adequado;
-   serviços de automação ou servidores.

Assim, seria possível verificar o preço em intervalos definidos.

### Evitar notificações repetidas

Outra melhoria seria armazenar o último preço notificado e enviar uma
nova mensagem somente quando houver uma mudança relevante.

## 🔐 Boas práticas

-   Nunca publique tokens do Telegram.
-   Não coloque credenciais diretamente no código em projetos públicos.
-   Utilize `WebDriverWait` em vez de depender somente de
    `time.sleep()`.
-   Adicione tratamento de exceções.
-   Verifique o status e o conteúdo das respostas da API.
-   Mantenha as dependências atualizadas.
-   Respeite os termos de uso e as regras do site monitorado.

## 📄 Licença

Adicione aqui a licença escolhida para o projeto. Por exemplo:

``` text
MIT License
```

Caso seja um projeto pessoal ou acadêmico, esta seção também pode
informar essa finalidade.

## 👤 Autor

**Raphael Campos Squilaro**

Projeto: **Amazon Price Tracker com Selenium e Telegram**
