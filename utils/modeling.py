from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from sklearn.naive_bayes import MultinomialNB, ComplementNB, BernoulliNB
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
# from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.svm import LinearSVC

import pandas as pd
import pickle
from scipy.sparse import spmatrix
import matplotlib.pyplot as plt
import seaborn as sns

def split_data(dataset: pd.DataFrame):
    
    dataset = dataset[dataset['label'] != 'unsup']
    
    test = dataset[dataset['type'] == 'test']
    train = dataset[dataset['type'] == 'train']
    
    X_train = train['reviewText']
    X_test = test['reviewText']
    
    y_train = train['label']
    y_test = test['label']
    
    return X_train, y_train, X_test, y_test

def preprocess_text(raw_text: str):
    
    tokens = word_tokenize(raw_text.lower())

    lemmatizer = WordNetLemmatizer()
    
    lemmatized_tokens = [
        lemmatizer.lemmatize(token)  
        for token in tokens 
        if len(token) > 2
            and token.isalpha() 
            and token not in set(stopwords.words('english'))
            # and token not in set(stopwords.words('french'))
    ]
    
    return ' '.join(lemmatized_tokens)

def fetch_stopwords():
    '''Return customized stopwords'''
    
    filepath = "../data/processed/My_stopwords.txt"
    all_stopwords = set(stopwords.words('english'))
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            raw_data = f.read()
            
        data_fetch = raw_data.split(",")
        mine_stopwords = [word.strip().strip('"').strip("'").lower() for word in data_fetch if word.strip()]
        all_stopwords.update(mine_stopwords)

    except FileNotFoundError:
        print("Le fichier My_stopwords.txt est introuvable. Les stopwords par défaut seront utilisés.")

    except Exception as e:
        print(f"Une erreur est survenue : {e}")
    
    return all_stopwords
    
def preprocessing(book_text: str):
    
    # recuperer chaque review de chaque ligne de la dataframeZ
    lines = [line.strip() for line in book_text.split("\n") if line.strip()]

    # Tokenisation
    tokens = []
    for line in lines:
        tokens.extend(word_tokenize(line))

    # mine_stopwords = fetch_stopwords()
    english_stopwords = set(stopwords.words('english'))
    

    clean_tokens = [
        w.lower() for w in tokens 
        if w.isalpha() and len(w) > 1
    ]
    
    clean_tokens = [
        w for w in clean_tokens 
        if # w not in mine_stopwords and  
        w not in english_stopwords
    ]

    # lemmatisation
    lemmatizer = WordNetLemmatizer()
    lemmatized_words = [
        lemmatizer.lemmatize(word, 'n') 
        for word in clean_tokens
    ]

    
    processed_text = ' '.join(lemmatized_words)

    return processed_text

# ======================================

tfidf_model = TfidfVectorizer(
    stop_words='english', 
    # max_features=10000, 
    max_df=0.9, 
    min_df=2, 
    # token_pattern=r'\b\w{5,}\b'
)

def transform_train_test(train, test):
    
    train_transformed = tfidf_model.fit_transform(train)
    test_transformed = tfidf_model.transform(test)
    
    with open('../data/processed/tfidf.pkl', 'wb') as f:
    
        pickle.dump({'model' : tfidf_model}, f)

    return train_transformed, test_transformed


def render_best_model(X: spmatrix, y: pd.Series) -> list:
    
    result = list()
    
    models = {
        'mnb' : MultinomialNB(),
        'lor' : LogisticRegression(random_state=42),
        'bnb' : BernoulliNB(),
        'cmnb' : ComplementNB(),
        # 'rdf' : RandomForestClassifier(random_state=42),
        'lsvc' : LinearSVC(random_state=42, max_iter=10000) 
    }
    
    params = {
        'mnb' : {'alpha' : [1, 10, 25, 50, 100]} ,
        'lor' : {'C' : [1, 10, 25, 50, 100]},
        'bnb' : {'alpha': [1, 10, 25, 50, 100]},
        'cmnb' : {'alpha': [1, 10, 25, 50, 100]},
        # 'rdf' : {'n_estimators': [50, 100, 150]},
        'lsvc' : {'C' : [1, 10, 25, 50, 100] }
    }   

    for name, model in models.items():
        
        print('\n=======================')
        print(f'Processing with {name}')
        
        param = params[name]
                
        
        
        grid_search = GridSearchCV(model, param, cv=5, scoring='accuracy')
        grid_search.fit(X, y)
        
        result.append({
            'model' : model,
            'best_param' : grid_search.best_params_,
            'score' : grid_search.best_score_
        })

        print(f"Best parameters: {grid_search.best_params_}")
        print(f"Best score: {grid_search.best_score_:.4}")
        
    return result
        
def render_tweet_tfidf(words: str):
    
    words = preprocessing(words)
    
    try:
        
        with open('../data/processed/tfidf.pkl', 'rb') as f:
            
            content = pickle.load(f)
            
        tfidf = content['model']
        
        return tfidf.transform([words])
    
    except FileNotFoundError:
        
        print('Tf-Idf model not found. You may need to run generate_model notebook before.')
        
def predict_tweet_label(tweet: str):
    
    print('\nMaking prediction ..')    
    
    transformed_tweet = render_tweet_tfidf(tweet)
    if not isinstance(transformed_tweet, spmatrix):
        
        print('Error while tranforming tweet')
        return
    
    try:
        
        with open('../data/processed/best_model.pkl', 'rb') as f:
            
            content = pickle.load(f)
        
        model = content['model']
        
        return model.predict(transformed_tweet)[0]
    
    except FileNotFoundError:
        
        print('Best model not found. You may need to run generate_model notebook before.')
        
if __name__ == '__main__':
    
    sentence = input('enter a review: ')
    prediction = predict_tweet_label(sentence)
    print(sentence, '\nTag: ', prediction)
    
def display_cm_heatmap(confusion_matrix):
    
    plt.figure(figsize=(12, 10))
    sns.heatmap(confusion_matrix, annot=True, fmt='d', cmap='Reds', 
            xticklabels=['pos', 'neg'],
            yticklabels=['pos', 'neg'],
            cbar_kws={'label': 'Predictions'})
    plt.title(f'Confusion matrix')
    plt.tight_layout()
    plt.show()