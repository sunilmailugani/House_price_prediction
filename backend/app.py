from flask import Flask,jsonify,request
from xgboost import XGBRegressor
import joblib
import pandas as pd

app=Flask(__name__)
data=pd.read_csv("house.csv")

# print(data.head())
x=data[["bedrooms",'bathrooms','sqft_living','sqft_lot','floors','waterfront','view','condition','sqft_above']]
y=data["price"]
model=XGBRegressor()
model.fit(x,y)
model_file=joblib.dump(model,"modell.pkl")
# print("hlo sunil")
@app.route("/",methods=['POST'])
def verify():
    data=request.get_json()
    model=joblib.load("modell.pkl")
    Ldata=[[data["bedrooms"],data["bathrooms"],data["sqft_living"],data["sqft_lot"],data["floors"],data["waterfront"],data["view"],data["condition"],data["sqft_above"]]]
    prediction=model.predict(Ldata)
    resullt=int(prediction)
    return jsonify({"message":"Api is working","price":resullt}),200


app.run(debug=True)

