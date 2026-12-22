<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Come contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Grazie per l'attenzione. Questo repository è un registro pubblico degli impegni: uno strumento nella libreria standard di Python più voci firmate,
solo in aggiunta e collegate da hash, con prove OpenTimestamps. La sua storia è il prodotto, quindi alcune regole differiscono da quelle di un progetto ordinario.

## Configurazione

```bash
python3 -m unittest discover -s tests -v
python3 eilikrineia.py verify
```

## Il controllo

Dopo ogni modifica devono essere superati tutti i seguenti controlli, eseguiti anche dalla CI:

```bash
set -o pipefail
python -m unittest discover -s tests -v && \
python eilikrineia.py verify && \
ruff format --check . && ruff check .
```

## Regole

1. **Non modificare mai una voce.** `chain/` è solo in aggiunta; `history/` (i registri congelati v0 e v1) e `keys/allowed_signers` cambiano solo tramite una voce firmata dal proprietario; le prove di marcatura temporale in `stamps/` non si modificano.
2. **È stato pubblicato un avviso di sicurezza relativo alla versione 1.0.0:** non usarla come base per nuovi sviluppi (vedi `.github/SECURITY.md`).
3. **Aggiungi o aggiorna un test per ogni comportamento che modifichi.**
4. **Nessun dato privato.** Niente percorsi personali, token o indirizzi e-mail privati.

## Benvenuto

Un comando della documentazione che fallisce; `verify` che fallisce su una copia non modificata; un bug nello strumento; un errore nella documentazione.

## Pull request

Descrivi che cosa è cambiato e perché in poche righe. Tieni i commit piccoli; i messaggi di commit sono in inglese, all'imperativo, con un titolo di
al massimo 50 caratteri. Le modifiche arrivano su `main` solo tramite una pull request che supera i controlli della CI.

Contribuendo accetti che il tuo contributo sia concesso in licenza Apache-2.0 per il codice e CC-BY-4.0 per testo e dati, come indicato in `NOTICE`.

## Sicurezza

Segnala le vulnerabilità in privato tramite la segnalazione privata di vulnerabilità di GitHub; vedi `.github/SECURITY.md`.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).
