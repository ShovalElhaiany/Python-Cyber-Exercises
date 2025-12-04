# 🐍 Python Cyber Exercises & Mini Projects

This repository contains a variety of Python exercises and projects written during Infinity Labs' **Cyber Research** program.  
The goal of the repo is twofold:

1. **Learn Python deeply** — data structures, OOP, modules, exceptions, file handling, context managers, and more.  
2. **Apply cybersecurity concepts** — exploit development, brute force techniques, working with vulnerable binaries, log manipulation, and general offensive tooling.

In addition, the repository includes a small **full-stack mini-project** (`weather_project`) demonstrating Python backend skills and API usage.

---

## 📁 Repository Structure

```

.
├── exercises/                     # Python fundamentals & general programming
├── exploites/                     # Exploit development training
├── files_&*context_managers/      # CSV parsing, file APIs, context managers
├── scopes*&_modules/              # Understanding modules, imports & scopes
├── tests/                         # Basic unit tests
└── wether_project/                # Full-stack API + web frontend mini-app

````

---

## 🧩 Modules Overview

### 🟦 **exercises/**
Python basics and intermediate topics:
- `python_data_structure.py` — lists, sets, dicts, tuples  
- `python_functions.py` — functions, args, kwargs  
- `python_exceptions.py` — exception handling  
- `python_oop_basic.py` — OOP fundamentals  
- `syslog_logger.py` — simple log generator (useful in SIEM / log analysis labs)  
- `brute_force.py` — intro to brute-force logic  
- `python_intro.py`, `intro.py` — first steps in Python  

---

### 🔥 **exploites/**
Hands-on exploit development labs using Python + vulnerable C binaries:

- **exercise_1** — basic overflow + python exploit  
- **exercise_2** — interacting with a vulnerable program using Python  
- **exercise_3** — Python payload builder + exploitation of `shell_me.c`  
- **exercise_4** — additional vulnerable binary for practice  

Great for understanding:
- Memory corruption  
- Shellcode fundamentals  
- Payload generation  
- Automation of exploitation  

---

### 📄 **files_&_context_managers/**
- Working with **CSV files**, file IO, and safe resource handling  
- Understanding Python’s `with` statement  
- `corona.csv` included for parsing practice  

---

### 🧱 **scopes_&_modules/**
- Import mechanisms  
- Module namespaces  
- Mutable vs immutable behavior across modules  

---

### 🧪 **tests/**
Simple, clean unit tests verifying OOP & function logic.

---

### 🌦️ **wether_project/**  *(Full-Stack Python Mini App)*
A small but complete API-driven project built in Python.

Includes:
- `app.py` — Flask app  
- `weather.py` — API wrapper around an external weather service  
- `templates/` — Jinja2 HTML templates (`index.html`, `forecast.html`)  
- `static/styles.css` — styling  
- `requirements.txt` — dependencies  

Concepts practiced:
- Calling external APIs  
- Backend-to-frontend flow  
- Template rendering  
- Error handling  
- Minimal full-stack app structure  

---

## 🎯 Learning Goals

✔ Master Python fundamentals through real exercises  
✔ Use Python to interact with vulnerable binaries  
✔ Build exploit scripts and payload generators  
✔ Work with filesystem, logs, CSVs, and context managers  
✔ Understand modules, namespaces, and scopes  
✔ Build and deploy a small full-stack Python project  
✔ Strengthen cybersecurity skills with offensive-coding practice  

---

## ▶️ Running the Projects

### Run simple Python exercises:
```bash
python3 exercises/python_oop_basic.py
````

### Run exploit scripts:

```bash
cd exploites/exercies_1
python3 exploit_1.py
```

### Run the full-stack weather project:

```bash
cd wether_project
pip install -r requirements.txt
python3 app.py
```
