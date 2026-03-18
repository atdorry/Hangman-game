# 🪦 Hangman Game

A classic terminal-based Hangman word-guessing game built in Python with difficulty levels, a hint system, colored output, and score tracking across rounds.

---

## ✨ Features

- ✅ **3 difficulty levels** — Easy / Medium / Hard (different word pools + lives)
- ✅ **ASCII art gallows** — builds progressively with each wrong guess
- ✅ **Hint system** — reveals a random letter (limited uses per difficulty)
- ✅ **Colored output** — green for correct, red for wrong, yellow for hints
- ✅ **Score tracking** — wins, losses, win rate, and best streak across rounds
- ✅ **Input validation** — handles duplicates, numbers, and multi-char input
- ✅ **Play again** — keeps going until you quit

---

## 🎮 How to Play

```bash
python hangman.py
```

1. Choose a difficulty level
2. Guess one letter at a time
3. Type `?` to use a hint (limited per difficulty)
4. Guess the full word before the hangman is complete

---

## 🎯 Difficulty Levels

| Level  | Lives | Hints | Word Examples |
|--------|-------|-------|---------------|
| Easy   | 8     | 3     | cat, sun, map |
| Medium | 7     | 2     | python, castle, violin |
| Hard   | 6     | 1     | algorithm, cryptography |

---

## 📦 Requirements

No external libraries — pure Python standard library.

```bash
python hangman.py   # Python 3.10+
```

---

## 📄 License

MIT License

---

## 👤 Author

**Abdelrahman Tamer Dorry**
AI Engineering Student — Galala University
[LinkedIn](https://www.linkedin.com/in/abdelrahman-dorry) · [GitHub](https://github.com/atdorry)
