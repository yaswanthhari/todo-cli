<div align="center">

# ✅ To-Do List Manager

**A fast, colourful and persistent task manager for your terminal**

![Python](https://img.shields.io/badge/Python-3.6%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-None-2EA44F?style=for-the-badge)
![Storage](https://img.shields.io/badge/Storage-Text_File-F59E0B?style=for-the-badge)
![Internship](https://img.shields.io/badge/Elevate_Labs-Task_2-6C47FF?style=for-the-badge)

[Features](#-features) • [Preview](#-preview) • [Quick Start](#-quick-start) • [How It Works](#-how-it-works) • [Author](#-author)

</div>

---

## 📖 Overview

A console-based to-do application built in pure Python as **Task 2 of the Python Developer Internship at Elevate Labs**. Tasks are saved to a text file, so they are still there the next time you open the app.

## ✨ Features

| Feature | Description |
|---|---|
| ➕ **Add** | Create tasks with High, Medium or Low priority |
| 👀 **View** | Colour-coded table with a progress bar |
| ✔️ **Complete** | Mark tasks as done |
| ✏️ **Edit** | Change a task description |
| 🗑️ **Remove** | Delete with a confirmation prompt |
| 🔍 **Search** | Find tasks by keyword |
| 💾 **Persistence** | Automatic saving after every change |

## 📸 Preview

<div align="center">

![To-do list manager running in the terminal](screenshot.png)

</div>

## 🚀 Quick Start

```bash
git clone https://github.com/yaswanthhari/todo-cli.git
cd todo-cli
python todo.py
```

## ⚙️ How It Works

```mermaid
flowchart LR
    A([Start]) --> B[Load tasks.txt]
    B --> C[Show menu]
    C --> D{Choice}
    D -->|Add, Done, Edit, Remove| E[Update list]
    E --> F[Save to file]
    F --> C
    D -->|View, Search| G[Display tasks]
    G --> C
    D -->|Quit| H([Exit])
```

Each line in `tasks.txt` stores one task as `status|priority|title`:

```text
0|High|Submit internship task
1|Low|Read Python docs
```

## 🧠 Concepts Demonstrated

- **File handling:** `open()` with context managers, and safe saving through a temporary file
- **Lists and dictionaries:** in-memory task storage
- **String manipulation:** `strip()`, `split()`, `lower()` and f-string formatting
- **Error handling:** a missing file or bad input does not crash the app

## 📁 Project Structure

```
todo-cli/
├── todo.py           # Application code
├── tasks.txt         # Saved tasks (created automatically)
├── screenshot.png    # Terminal preview
└── README.md         # Documentation
```

## 👤 Author

** T Yaswanth Hari**
B.Tech, Siddharth Institute of Engineering & Technology, Puttur

[![GitHub](https://img.shields.io/badge/GitHub-yaswanthhari-181717?style=flat-square&logo=github)](https://github.com/yaswanthhari)
