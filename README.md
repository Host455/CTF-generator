# 💀 CTF Challenge Generator

A web-based Capture The Flag (CTF) challenge generator built with Streamlit for cybersecurity training and portfolio demonstration.

🔗 **Live Demo:** https://ctf-generator.streamlit.app

---

## ✨ Features

- **5 Challenge Categories:** Web, Crypto, Forensics, Binary, Steganography
- **Real-time Scoring** with progress tracking
- **Hint System** (3 hints per challenge)
- **Cyber/terminal themed UI**
- **Docker Support**

---

## 🛠️ Tech Stack

- Python + Streamlit
- SQLite (session storage)
- bcrypt (flag hashing)
- Docker (containerization)

---

## 🚀 Quick Start

```bash
# Clone repository
git clone https://github.com/chithrasagadevan2008-lgtm/CTF-generator.git
cd CTF-generator

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run streamlit_app.py

🎮 Sample Flags
Category	Challenge	Flag
Web	SQL Injection 101	CTF{sqli_is_ez}
Crypto	Caesar Cipher	CTF{caesar_shift_12}
Forensics	Hexdump Analysis	CTF{hex_dump}
Binary	Buffer Overflow 101	CTF{buffer_overflow_basics}
Stego	LSB Image Stego	CTF{lsb_stego_master}

📁 Structure
text
ctf-generator/
├── streamlit_app.py      # Main app
├── requirements.txt      # Dependencies
├── assets/style.css      # Cyber theme
├── challenges/           # Challenge files
│   ├── web.py
│   ├── crypto.py
│   ├── forensics.py
│   ├── binary.py
│   └── stego.py
└── utils/                # Utilities
    └── flag_manager.py

