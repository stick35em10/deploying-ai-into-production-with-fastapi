# Import the necessary module
import xgboost as xgb
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd

# Instantiate an XGBoost regressor
model = xgb.XGBRegressor()

# Load the pre-trained model
model.load_model('./model-info/model_rossmann.json')

# Print the type of the loaded model
print(f"Loaded model type: {type(model)}")

# Initialize FastAPI app
app = FastAPI()

# Define a Pydantic model for input data
class Store(BaseModel):
    Store: int
    DayOfWeek: int
    Open: int
    Promo: int
    SchoolHoliday: int
    CompetitionDistance: float
    CompetitionOpenSinceMonth: int
    CompetitionOpenSinceYear: int
    Promo2: int
    Promo2SinceWeek: int
    Promo2SinceYear: int
    Year: int
    Month: int
    Day: int
    WeekOfYear: int
    StoreType_b: int = 0
    StoreType_c: int = 0
    StoreType_d: int = 0
    Assortment_b: int = 0
    Assortment_c: int = 0
    StateHoliday_a: int = 0
    StateHoliday_b: int = 0
    StateHoliday_c: int = 0
    PromoInterval_Feb_May_Aug_Nov: int = 0
    PromoInterval_Jan_Apr_Jul_Oct: int = 0
    PromoInterval_Mar_Jun_Sept_Dec: int = 0

# Define the prediction endpoint
@app.post("/predict")
async def predict(store_data: Store):
    # Convert input data to a Pandas DataFrame
    # The order of columns must match the training data of the model
    input_df = pd.DataFrame([store_data.dict()])

    # Rename columns to match the model's expected feature names
    input_df = input_df.rename(columns={
        "PromoInterval_Feb_May_Aug_Nov": "PromoInterval_Feb,May,Aug,Nov",
        "PromoInterval_Jan_Apr_Jul_Oct": "PromoInterval_Jan,Apr,Jul,Oct",
        "PromoInterval_Mar_Jun_Sept_Dec": "PromoInterval_Mar,Jun,Sept,Dec"
    })


    # Make prediction
    prediction = float(model.predict(input_df)[0])

    return {"prediction": prediction}