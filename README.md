# Working with Ollama

- Package: 'rich'
    - https://pypi.org/project/rich
    - https://github.com/Textualize/rich
    - https://rich.readthedocs.io/en/latest

- Package: 'ollama-python'
    - https://ollama.com
    - https://pypi.org/project/ollama
    - https://github.com/ollama/ollama-python

- Package: 'googletrans'
    - https://pypi.org/project/googletrans
    - https://github.com/ssut/py-googletrans

- Package: 'dotenv-python'
    - https://pypi.org/project/dotenv-python
    - https://github.com/TsuiJie/dotenv-python

- Package: 'deep-translator'
    - https://pypi.org/project/deep-translator
    - https://github.com/nidhaloff/deep-translator

---

### References

- Package: 'googletrans'
    - دارد Conflict این کتابخانه خیلی مشهور است، ولی متاسفانه

- Package: 'deep-translator'
    - https://deep-translator.readthedocs.io/en/latest

---

### Setup Environment

```bash
python -m venv .venv
```

```bash
.\.venv\Scripts\activate
```

```bash
python -m pip list
```

```bash
python -m pip install -U pip
```

```bash
python -m pip install -U rich
```

```bash
python -m pip install -U ollama
```

```bash
python -m pip install -U python-dotenv
```

```bash
python -m pip install -U deep-translator
```

- For Jupiter Notebook

```bash
python -m pip install -U ipython
```

```bash
python -m pip install -U ipykernel
```

```bash
python -m pip install -U ipywidgets
```

```bash
python -m pip list
```

Now! We Create / Modify / Delete / Run the Source Codes...

```bash
deactivate
```

---

### Notes

- نکته بسیار مهم! برای بر طرف کردن تداخل کتابخانه‌ها
- به طور هم‌زمان، نسبت به نصب کتابخانه‌ها، اقدام می‌کنیم
    - python -m pip install -U ollama deep-translator

---

### Learning Order

- learn.py
- app.py
    - dt_ollama.py
    - dt_llm_utility.py
- display_all_downloaded_models.py

---
