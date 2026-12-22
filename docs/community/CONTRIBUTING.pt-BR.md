<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Como contribuir

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Obrigado por dar uma olhada. Este repositório é um livro-razão público de compromissos: uma ferramenta em Python com biblioteca padrão mais entradas assinadas, encadeadas por hash e somente de acréscimo, com provas do OpenTimestamps. O histórico é o produto, então algumas regras diferem das de um projeto comum.

## Configuração

```bash
python3 -m unittest discover -s tests -v
python3 eilikrineia.py verify
```

## Verificações obrigatórias

Todas as verificações abaixo devem passar após cada mudança (são as mesmas executadas pelo CI):

```bash
set -o pipefail
python -m unittest discover -s tests -v && \
python eilikrineia.py verify && \
ruff format --check . && ruff check .
```

## Regras

1. **Nunca edite uma entrada.** `chain/` é somente de acréscimo; `history/` (os livros-razão congelados v0 e v1) e `keys/allowed_signers` só mudam por meio de uma entrada assinada pelo dono; as provas de carimbo de tempo em `stamps/` não são editadas.
2. **Há um aviso de segurança publicado sobre a versão 1.0.0:** não a use como base para novos desenvolvimentos (veja `.github/SECURITY.md`).
3. **Adicione ou atualize um teste para cada comportamento que você mudar.**
4. **Sem dados privados.** Sem caminhos pessoais, tokens ou endereços de e-mail privados.

## Boas-vindas

Um comando da documentação que falha; `verify` falhando em uma cópia não modificada; um bug na ferramenta; um erro de documentação.

## Pull requests

Descreva o que mudou e por quê em poucas linhas. Mantenha os commits pequenos; as mensagens de commit são em inglês, no imperativo, com título de no máximo 50 caracteres. As mudanças chegam à `main` somente por meio de um pull request que passe nas verificações do CI.

Ao contribuir, você concorda que sua contribuição seja licenciada sob Apache-2.0 para o código e CC-BY-4.0 para texto e dados, conforme indicado em `NOTICE`.

## Segurança

Relate vulnerabilidades de forma privada por meio do relato privado de vulnerabilidades do GitHub; veja `.github/SECURITY.md`.

A participação segue o [Código de Conduta](../../CODE_OF_CONDUCT.md).
