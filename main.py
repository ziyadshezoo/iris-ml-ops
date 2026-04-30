from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import os

app = FastAPI()

# تعريف شكل البيانات اللي الموديل مستنيها
class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

# تحميل الموديل (تأكد من المسار الخاص بك)
MODEL_PATH = "mlruns\\20260428_075743\\model.joblib" # <--- غير الـ ID ده!

if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
    print("✅ Model loaded successfully!")

@app.post("/predict")
def predict(iris: IrisInput):
    try:
        # تحويل البيانات من الكلاس لشكل ليستة للموديل
        data = [[
            iris.sepal_length, 
            iris.sepal_width, 
            iris.petal_length, 
            iris.petal_width
        ]]
        prediction = model.predict(data)
        return {"prediction": int(prediction[0])}
    except Exception as e:
        return {"error": str(e)}