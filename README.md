# POTTERS_Computadores-S.A.
Desafio do curso de Sistemas Inteligentes em Python do Senac-Unisinos

# SGAT – Sistema de Gerenciamento de Assistência Técnica

## Integrantes
- Nome 1
- Nome 2
- Nome 3
- Nome 4

## Descrição
Aplicação desktop em Python + Tkinter para gerenciar ordens de serviço
de uma assistência técnica de informática. Permite cadastrar, listar,
pesquisar, alterar situação, remover OS e acompanhar indicadores
financeiros, com dados armazenados em memória.

## Funcionalidades
- Cadastro de OS com numeração automática
- Listagem e pesquisa por nome ou número
- Alteração de situação (Pendente → Em andamento → Concluído → Entregue)
- Remoção de OS
- Limpeza do formulário
- Validação de dados
- Indicadores e controle financeiro

## Como executar
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

pip install -r requirements.txt
python main.py
