## 🔧 Installation

### 1. Cloner le dépôt

1) Clone le repo
2) cd agent-financier

### 2. Creer env

- Pour Linux
1) python3 -m venv venv
2)source venv/bin/activate

- Pour Windows
1) python -m venv venv
2) venv\Scripts\activate

### 3. Charger les dépendances

1) pip install -r requirements.txt

### 4. Copier .env.example

1) cp .env.example .env
2) remplacer dans .env les variables OPENAI_API_KEY et TAVILY_API_KEY

### 5. Init DB

1) python init_db.py

### 6. Lancer Streamlit et API REST

1) streamlit run app.py (http://localhost:8501)
2) python api.py (http://localhost:8000)
