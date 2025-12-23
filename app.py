import joblib
import numpy as np
import pandas as pd
from flask import Flask,request,jsonify

app=Flask(__name__)
with open('xgb_model.pkl','rb') as f:
    model=joblib.load(f)

def preprocessing_input(data):
    data['smoker']=data['smoker'].map({'no':0,'yes':1})

    return data

def make_prediction(data):
    prediction_log=model.predict(data)
    prediction_original=np.expm1(prediction_log)
    return prediction_original

@app.route('/predict',methods=['GET','POST'])
def predict():
    if request.method=='GET':
        return jsonify({'reaponse':'Please Use POST Method To Make Prediction'})
    data=request.get_json()
    features=data['features']
    data=pd.DataFrame([features])

    data=preprocessing_input(data)
    pred=make_prediction(data)

    out={}
    cnt=1
    for p in pred:
        out[f'prediction_{cnt}']=float(p)
        cnt+=1

    return jsonify(out)    




@app.route('/Medical Insurance',methods=['GET','POST'])
def home():
    return jsonify({'response':'Welcome to the Medical Insurance Prediction API'})

if __name__=='__main__':
    app.run(host='0.0.0.0',port=5000,debug=True)