⚙️ Como Executar o Projeto

Certifique-se de ter o Python 3 instalado em sua máquina (especialmente se estiver rodando no Linux Ubuntu).

    1. Clone o repositório ou baixe os arquivos para o seu computador:
    Bash

    git clone [https://github.com/SEU-USUARIO/nome-do-repositorio.git](https://github.com/SEU-USUARIO/nome-do-repositorio.git)
    cd nome-do-repositorio

    2. Execute o arquivo principal (main.py):
    Bash

    python3 main.py

    3. Navegue pelas opções do menu diretamente no seu terminal!


🧠 Conceitos Aplicados (Aprendizados)

Encapsulamento e Propriedades: Uso de atributos protegidos (_nome, _telefone, _email) combinados com decoradores @property e setters para validar dados de entrada.

Serialização de Dados: Conversão de objetos complexos em dicionários (to_dict) para salvamento estruturado em formato JSON e re-instanciação automática na leitura.

Tratamento de Erros: Prevenção de quebras de execução causadas por arquivos inexistentes ou entradas inválidas do usuário.

👨‍💻 Autor

Desenvolvido durante o segundo período da faculdade de Análise e Desenvolvimento de Sistemas (ADS), com foco em fortalecer a lógica de programação, arquitetura de software e engenharia de código.


# 📱 Agenda de Contatos em Python (POO)

Um sistema completo de agenda de contatos desenvolvido em **Python**, estruturado com os conceitos de **Programação Orientada a Objetos (POO)**, persistência de dados em arquivos **JSON** e interface interativa via terminal otimizada para sistemas Linux (Ubuntu).

Este projeto faz parte do meu portfólio de estudos em Análise e Desenvolvimento de Sistemas (ADS), aplicando boas práticas de desenvolvimento de software, encapsulamento, tratamento de exceções e controle de versão com Git e GitHub.

---

## 🚀 Funcionalidades

- **Cadastro de Contatos:** Adiciona novos contatos com validações robustas para evitar campos vazios.
- **Listagem Geral:** Exibe todos os contatos cadastrados informando visualmente o status de favoritos.
- **Busca por Nome:** Localiza rapidamente um contato específico de forma flexível (case-insensitive).
- **Edição de Contatos:** Permite atualizar dados de forma seletiva (mantendo os dados antigos caso nenhum novo valor seja informado).
- **Remoção de Contatos:** Exclui contatos da agenda de forma segura pelo nome.
- **Sistema de Favoritos:** Permite alternar o status de favorito de um contato e listar isoladamente apenas os favoritos.
- **Persistência de Dados (JSON):** Salva e carrega automaticamente os dados em um arquivo `agenda.json`, garantindo que as informações não sejam perdidas ao fechar o programa.
- **Limpeza de Terminal:** Interface dinâmica e limpa, utilizando comandos nativos do Linux (`clear`).

---

## 🛠️ Tecnologias Utilizadas

- **Python 3** (Linguagem principal)
- **Programação Orientada a Objetos (POO)** (`@property`, Setters, Encapsulamento)
- **Biblioteca Padrão do Python** (`json`, `os`)
- **Tratamento de Exceções** (`try`, `except`, `ValueError`, `FileNotFoundError`)
- **Git e GitHub** (Controle de versão e versionamento)
- **Linux Ubuntu** (Ambiente de desenvolvimento)

---

## 📁 Estrutura do Projeto

O projeto está modularizado para separar a lógica de negócios da interface do usuário:

```text
agenda-contatos/
│
├── classes.py      # Contém as classes Contato e Agenda (Regras de negócio e POO)
├── main.py         # Contém o menu interativo, controle de fluxo e terminal
├── agenda.json     # Arquivo gerado automaticamente para persistência dos dados
└── README.md       # Documentação do projeto