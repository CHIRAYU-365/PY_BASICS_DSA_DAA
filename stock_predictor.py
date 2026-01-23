import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,r2_score

def load_data(path):
    df=pd.read_csv(path)
    df=df[["Open","High","Low","Close","Volume"]]
    df["Target"]=df["Close"].shift(-1)
    df.dropna(inplace=True)
    return df

def train_model(df):
    X=df.drop("Target",axis=1)
    y=df["Target"]
    model=LinearRegression()
    model.fit(X,y)
    preds=model.predict(X)
    mse=mean_squared_error(y,preds)
    r2=r2_score(y,preds)
    return model,mse,r2

def predict_next(model,latest):
    return model.predict([latest])[0]

def main():
    print("="*60)
    print(" STOCK PRICE PREDICTION SYSTEM ")
    print("="*60)
    path=input("Enter stock CSV file path: ").strip()
    try:
        df=load_data(path)
    except:
        print("Invalid CSV format")
        return
    model,mse,r2=train_model(df)
    latest=df.drop("Target",axis=1).iloc[-1].values
    prediction=predict_next(model,latest)
    trend="UP" if prediction>latest[3] else "DOWN"
    print("\nModel Evaluation:")
    print("MSE :",round(mse,4))
    print("R2  :",round(r2,4))
    print("\nPrediction:")
    print("Next Day Close Price :",round(prediction,2))
    print("Trend Direction      :",trend)

if __name__=="__main__":
    main()
