<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# איך לתרום

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · **עברית**

תודה על ההתעניינות. המאגר הזה הוא פנקס ציבורי של התחייבויות: כלי בספרייה הסטנדרטית של Python בתוספת רשומות חתומות,
להוספה בלבד ומשורשרות באמצעות hash, עם הוכחות OpenTimestamps. ההיסטוריה שלו היא המוצר, ולכן כמה כללים שונים מפרויקט רגיל.

## הגדרה

```bash
python3 -m unittest discover -s tests -v
python3 eilikrineia.py verify
```

## בדיקות חובה

לאחר כל שינוי, כל הבדיקות הבאות חייבות לעבור בהצלחה (אלה הבדיקות שמערכת ה-CI מריצה):

```bash
set -o pipefail
python -m unittest discover -s tests -v && \
python eilikrineia.py verify && \
ruff format --check . && ruff check .
```

## כללים

1. **לעולם אל תערכו רשומה.** `chain/` הוא להוספה בלבד; `history/` (הפנקסים הקפואים v0 ו-v1) ו-`keys/allowed_signers` משתנים רק דרך רשומה חתומה בידי הבעלים; הוכחות חותמת הזמן ב-`stamps/` אינן נערכות.
2. **גרסה 1.0.0 מושפעת מהתראת אבטחה שפורסמה:** אל תבנו עליה (ראו `.github/SECURITY.md`).
3. **לכל שינוי בהתנהגות יש להוסיף בדיקה או לעדכן בדיקה קיימת.**
4. **אין נתונים פרטיים.** בלי נתיבים אישיים, אסימונים (tokens) או כתובות דוא"ל פרטיות.

## ברוכים הבאים

פקודה מהתיעוד שנכשלת; כשל של `verify` בעותק שלא בוצעו בו שינויים; באג בכלי; טעות בתיעוד.

## Pull requests

תארו בכמה שורות מה השתנה ולמה. שמרו על commits קטנים; הודעות ה-commit כתובות באנגלית, בצורת ציווי, עם כותרת של
50 תווים לכל היותר. שינויים מגיעים ל-`main` רק דרך pull request שעובר את בדיקות ה-CI.

בתרומתכם אתם מסכימים שהתרומה שלכם מורשית ברישיון Apache-2.0 עבור קוד וברישיון CC-BY-4.0 עבור טקסט ונתונים, כפי שמצוין ב-`NOTICE`.

## אבטחה

דווחו על פגיעויות באופן פרטי דרך הדיווח הפרטי על פגיעויות של GitHub; ראו `.github/SECURITY.md`.

ההשתתפות כפופה ל[קוד ההתנהגות](../../CODE_OF_CONDUCT.md).
