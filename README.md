# 🧮 UnitMaster

<div align="center">

# 🧮 UnitMaster

### A Modern Python Unit Conversion Toolkit

Convert between dozens of common measurement units with a fast, interactive command-line interface powered by Python and Pint.

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![Pint](https://img.shields.io/badge/Pint-Unit%20Conversion-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## ✨ Features

* 📏 Length Conversion
* ⚖️ Weight Conversion
* 🌡️ Temperature Conversion
* 🚗 Speed Conversion
* 💾 Storage Conversion
* ⏱️ Time Conversion
* 📐 Area Conversion
* 🧪 Volume Conversion
* ✅ Smart input validation
* 📜 Conversion history
* 🖥️ Interactive CLI
* ⚡ Fast and accurate conversions using Pint

---

## 🏗️ Architecture

```text
                User
                  │
                  ▼
            Interactive Menu
                  │
                  ▼
         Category Selection
                  │
                  ▼
          Input Validation
                  │
                  ▼
       Pint Conversion Engine
                  │
        ┌─────────┴─────────┐
        ▼                   ▼
 Result Formatter     History Manager
        │                   │
        └─────────┬─────────┘
                  ▼
          Terminal Output
```

---

## 📂 Project Structure

```text
UnitMaster/

├── data/
├── main.py
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## 🚀 Installation

```bash
git clone https://github.com/codedivaa/UnitMaster.git

cd UnitMaster

pip install -r requirements.txt

python main.py
```

---

## 💻 Example

```text
===============================
🧮 UnitMaster
===============================

1. Length
2. Weight
3. Temperature
4. Speed
5. Storage
6. Time
7. Area
8. Volume
9. History
0. Exit

Choose an option: 1

Enter value: 5
From unit: km
To unit: m

✅ 5 km = 5000 meter
```

---

## 🛠️ Built With

* Python
* Pint

---

## 📚 Skills Demonstrated

* Python Programming
* Command-Line Applications
* Input Validation
* Exception Handling
* Third-Party Libraries
* Clean Code
* Modular Design

---

## 🔮 Future Improvements

* Export history to CSV
* Colored terminal output
* Unit search
* Favorite conversions
* GUI version using Tkinter or CustomTkinter

---

## 📜 License

This project is licensed under the MIT License.

---

<div align="center">

⭐ If you found this project useful, consider giving it a star.

</div>
