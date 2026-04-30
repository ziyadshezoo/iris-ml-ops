import joblib 
import json
import os
from datetime import datetime
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def train_model():
    # 1. تجهيز الداتا
    data = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.2, random_state=42)

    # 2. إنشاء فولدر التجارب الرئيسي (mlruns)
    runs_dir = "mlruns"
    os.makedirs(runs_dir, exist_ok=True)
    
    # 3. تدريب الموديل
    n_estimators = 100
    model = RandomForestClassifier(n_estimators=n_estimators, random_state=42)
    model.fit(X_train, y_train)

    # 4. التقييم
    acc = accuracy_score(y_test, model.predict(X_test))
    
    # 5. إنشاء فولدر فرعي لكل "تجربة" باسم الوقت الحالي
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = os.path.join(runs_dir, run_id)
    os.makedirs(run_dir, exist_ok=True)
    
    # 6. حفظ النتائج (Metrics & Params) في ملفات JSON
    metrics = {"accuracy": acc}
    params = {"n_estimators": n_estimators}
    
    with open(os.path.join(run_dir, "metrics.json"), "w") as f:
        json.dump(metrics, f, indent=4)
    
    with open(os.path.join(run_dir, "params.json"), "w") as f:
        json.dump(params, f, indent=4)
    
    # 7. 🎯 حفظ الموديل نفسه (Model Serialization)
    # ده أهم جزء عشان نعرف نستخدمه في الـ API بعدين
    model_path = os.path.join(run_dir, "model.joblib")
    joblib.dump(model, model_path)

    # طباعة النتائج للتأكيد
    print("-" * 30)
    print(f"✅ Success! Training Complete.")
    print(f"📈 Accuracy: {acc}")
    print(f"📁 Run Directory: {run_dir}")
    print(f"💾 Model Saved At: {model_path}")
    print("-" * 30)

if __name__ == "__main__":
    train_model()