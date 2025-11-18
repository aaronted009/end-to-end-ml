from sklearn.feature_extraction.text import TfidfVectorizer
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from sklearn.model_selection import GridSearchCV
from sklearn.naive_bayes import MultinomialNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import LinearSVC

import pandas as pd
import numpy as np

def split_data(dataset: pd.DataFrame):
    
    test = dataset[dataset['type'] == 'test']
    train = dataset[dataset['type'] == 'train']
    
    X_train = train['review']
    X_test = test['review']
    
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

tfidf_model = TfidfVectorizer(
    stop_words='english', 
    max_features=10000, 
    max_df=0.8, 
    min_df=3, 
    token_pattern=r'\b\w{5,}\b'
)

def transform_train_test(train, test):
    
    train_transformed = tfidf_model.fit_transform(train)
    test_transformed = tfidf_model.transform(test)

    return train_transformed, test_transformed


def render_best_model(X, y):
    
    result = list()
    
    models = {
        'mnb' : MultinomialNB(),
        # 'knn' : KNeighborsClassifier(),
        'lsvc' : LinearSVC(random_state=42, max_iter=1000) 
    }
    
    params = {
        'mnb' : {'alpha' : [1, 3, 5, 10]} ,
        # 'knn' : {'n_neighbors' : [1, 3, 5, 10]} ,
        'lsvc' : {'C' : [1, 3, 5, 10] }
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
        print(f"Best score: {grid_search.best_score_}")
        
    return result
        
        