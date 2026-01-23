import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def load_data(path):
    df=pd.read_csv(path)
    df=df[["text","label"]]
    df.dropna(inplace=True)
    return df

def train(df):
    X_train,X_test,y_train,y_test=train_test_split(df["text"],df["label"],test_size=0.2,random_state=42)
    vectorizer=TfidfVectorizer(stop_words="english",max_df=0.7)
    X_train_vec=vectorizer.fit_transform(X_train)
    X_test_vec=vectorizer.transform(X_test)
    model=MultinomialNB()
    model.fit(X_train_vec,y_train)
    preds=model.predict(X_test_vec)
    acc=accuracy_score(y_test,preds)
    return model,vectorizer,acc

def predict_news(model,vectorizer,text):
    return model.predict(vectorizer.transform([text]))[0]

def main():
    print("="*60)
    print(" FAKE NEWS DETECTION SYSTEM ")
    print("="*60)
    path=input("Enter dataset CSV path: ").strip()
    try:
        df=load_data(path)
    except:
        print("Invalid dataset")
        return
    model,vectorizer,acc=train(df)
    print("Model Accuracy:",round(acc*100,2),"%")
    while True:
        news=input("\nEnter news text (or exit): ").strip()
        if news.lower()=="exit":
            break
        result=predict_news(model,vectorizer,news)
        print("Prediction:", "REAL" if result==1 else "FAKE")

if __name__=="__main__":
    main()
