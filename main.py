from fastapi import FastAPI
import uvicorn
import joblib
from pydantic import BaseModel

model = joblib.load('model_avacado.pkl')
scaler = joblib.load('scaler_avacado.pkl')


avacado_app = FastAPI()

class AvacadoSchema(BaseModel):
    firmness: float
    hue: int
    saturation: int
    brightness: int
    color_category: str
    sound_db: int
    weight_g: int
    size_cm3: int


@avacado_app.post('/predict', response_model=dict)
async def predict_avacado(avacado: AvacadoSchema):
    avacado_data = avacado.dict()



    color_category = avacado_data.pop('color_category')
    color_category_1_0 = [
        1 if color_category == 'purple' else 0,
        1 if color_category == 'green' else 0,
        1 if color_category == 'dark green' else 0,
    ]


    data = list(avacado_data.values()) + color_category_1_0

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]
    new_data = {
        1: 'hard',
        2: 'pre-conditioned',
        3: 'breaking',
        4: 'firm-ripe',
        5: 'ripe'
    }

    label = new_data.get(int(pred), 'Unknown')


    return {'Answer': label}

if __name__ == '__main__':
    uvicorn.run(avacado_app, host='127.0.0.1', port=9000)
