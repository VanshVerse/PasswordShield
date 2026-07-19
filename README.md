# 🔐 PasswordShield

A Python-based desktop application that checks password strength, detects common/breached passwords, estimates crack time, and generates strong, memorable passwords — all while keeping your data 100% local.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📖 About

Weak passwords are one of the leading causes of account compromise. Attackers commonly use **brute-force attacks**, **dictionary attacks**, and **precomputed wordlists** (like RockYou) to crack passwords in seconds.

**PasswordShield** is a beginner-friendly cybersecurity project built to demonstrate these concepts practically — helping users understand *why* their passwords are weak, and generate strong, unique passwords for every website without needing to remember them.

---

## ✨ Features

- ✅ **Password Strength Checker** — scores passwords (0–100) based on length, character variety, and composition
- ✅ **Common Password Detection** — flags passwords found in known breach wordlists
- ✅ **Crack Time Estimation** — estimates how long a brute-force attack would take to crack the password
- ✅ **Deterministic Password Generator** — turns any easy-to-remember password + website name into a unique, strong password (same input always produces the same output — no storage needed)
- ✅ **Copy to Clipboard** — one-click copy for generated passwords
- ✅ **Show/Hide Password Toggle**
- ✅ **Dark Hacker-Themed UI**

---

## 🛠️ Tech Stack

- **Language:** Python 3.14
- **GUI:** Tkinter (built-in)
- **Libraries:** `hashlib`, `re`, `string`, `pyperclip`

---

## 📂 Project Structure

```
PasswordShield/
│
├── main.py            # Entry point
├── gui.py             # All GUI code (Tkinter)
├── checker.py         # Password strength + common password logic
├── generator.py       # Deterministic password generator
├── cracktime.py       # Crack time estimation logic
├── database/
│   └── common_passwords.txt
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+ installed

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/PasswordShield.git
cd PasswordShield
pip install -r requirements.txt
```

### Run the app

```bash
python main.py
```

---

## 🔒 Privacy & Security Note

> Your password never leaves your device. All analysis and generation happen locally — nothing is stored, logged, or transmitted anywhere.

---

## 🧠 How the Deterministic Generator Works

Instead of storing generated passwords (a security risk if the storage is ever compromised), PasswordShield uses **SHA-256 hashing** to deterministically derive a strong password from:

```
your easy password + website name → SHA-256 hash → mapped to a strong password
```

The same input will **always** produce the same output, so you never need to save or remember the generated password — just regenerate it whenever you need it.

---

## 🔮 Future Improvements

- [ ] Password entropy calculation (bits)
- [ ] Dictionary attack demo (educational)
- [ ] PDF/TXT report export
- [ ] Full RockYou wordlist support (optional deep-check mode)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

Built as a learning project to understand practical cybersecurity concepts through code.
