<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Gracias por echar un vistazo. Este repositorio es un libro mayor público de compromisos: una herramienta en Python con biblioteca estándar más entradas firmadas, encadenadas por hash y de solo adición, con pruebas de OpenTimestamps. El historial es el producto, así que algunas reglas difieren de las de un proyecto común.

## Configuración

```bash
python3 -m unittest discover -s tests -v
python3 eilikrineia.py verify
```

## Comprobaciones obligatorias

Todo cambio debe dejar todo esto en verde (es lo que ejecuta el CI):

```bash
set -o pipefail
python -m unittest discover -s tests -v && \
python eilikrineia.py verify && \
ruff format --check . && ruff check .
```

## Reglas

1. **Nunca edites una entrada.** `chain/` es de solo adición; `history/` (los libros mayores congelados v0 y v1) y `keys/allowed_signers` cambian solo mediante una entrada firmada por el dueño; las pruebas de sello de tiempo en `stamps/` no se editan.
2. **Se ha publicado un aviso de seguridad sobre la versión 1.0.0:** no la uses como base para nuevos desarrollos (consulta `.github/SECURITY.md`).
3. **Añade o actualiza una prueba por cada comportamiento que cambies.**
4. **Sin datos privados.** Sin rutas personales, tokens ni direcciones de correo privadas.

## Bienvenido

Un comando de la documentación que falla; `verify` fallando en una copia sin modificar; un bug en la herramienta; un error de documentación.

## Pull requests

Describe qué cambió y por qué en pocas líneas. Mantén los commits pequeños; los mensajes de commit van en inglés, en imperativo, con un título de máximo 50 caracteres. Los cambios llegan a `main` solo mediante un pull request que pase las verificaciones del CI.

Al contribuir, aceptas que tu contribución se licencie bajo Apache-2.0 para el código y CC-BY-4.0 para el texto y los datos, como se indica en `NOTICE`.

## Seguridad

Reporta las vulnerabilidades de forma privada mediante el reporte privado de vulnerabilidades de GitHub; consulta `.github/SECURITY.md`.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).
