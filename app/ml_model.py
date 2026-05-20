import pickle
import pandas as pd
import logging

logger = logging.getLogger(__name__)

class CarPriceModel:
    def __init__(self, model_path='models/trained_model.pkl', scaler_path=None):
        with open(model_path, 'rb') as f:
            self.model = pickle.load(f)
        logger.info("✅ Model loaded (4 features: Year, Mileage, Brand_id, Model_id)")
    
    def predict(self, features: dict):
        # Переименовываем из формата API в формат модели
        renamed = {
            'year': 'Year',
            'mileage': 'Mileage',
            'brand_id': 'Brand_id',
            'model_id': 'Model_id'
        }
        
        mapped_features = {}
        for key, value in features.items():
            new_key = renamed.get(key, key)
            mapped_features[new_key] = value
        
        df = pd.DataFrame([mapped_features])
        
        # Только 4 признака, которые есть в модели
        features_order = ['Year', 'Mileage', 'Brand_id', 'Model_id']
        X = df[features_order]
        
        prediction = self.model.predict(X)[0]
        return round(float(prediction), 2)

model_instance = CarPriceModel()
logger.info("🚀 CarPriceModel ready")
