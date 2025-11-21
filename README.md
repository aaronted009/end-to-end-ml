### 1. Cloner le projet

```bash
git clone git@github.com:EpitechCodingAcademyPromo2026/C-DAT-300-COT-2-1-endtoendml-3.git
cd C-DAT-300-COT-2-1-endtoendml-3.git
```
### 2. Créer l'environnement virtuel

```bash
python3 -m venv .sentiment_analysis
source .sentiment_analysis/bin/activate  
```

### 3. Installer les packets
```bash
pip3 install -r requirements.txt
python3 -c "import nltk; nltk.download('vader_lexicon'); nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet')"
```### 1. Cloner le projet

```bash
git clone git@github.com:EpitechCodingAcademyPromo2026/C-DAT-300-COT-2-1-endtoendml-3.git
cd C-DAT-300-COT-2-1-endtoendml-3.git
```
### 2. Créer l'environnement virtuel

```bash
python3 -m venv .sentiment_analysis
source .sentiment_analysis/bin/activate  
```

### 3. Installer les packets
```bash
pip3 install -r requirements.txt
python3 -c "import nltk; nltk.download('vader_lexicon'); nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet')"
pip install sqlalchemy psycopg2-binary
```
### 4. Configurer le fichier .env
```bash
pip install python-dotenv
cp utils/.env_example utils/.env
```
### Installation et creation de la base de données
```bash
pip install python-dotenv
cp utils/.env_example utils/.env
```