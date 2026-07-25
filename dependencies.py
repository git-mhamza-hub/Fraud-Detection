from fastapi import FastAPI, Request
from contextlib import asynccontextmanager
import pickle, pandas

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting Up...!")
    with open('model.pkl', 'rb') as f:
        app.state.model = pickle.load(f)

    print("ML Model loaded successfully!")

    yield

    print("Shutting Down...!")

    del app.state.model

    print("Ml model clear from the memory.")


def predict_output(data: dict, request: Request):
    input_df = pandas.DataFrame([data])

    model = request.app.state.model

    predicted_class = model.predict(input_df)[0]

    return predicted_class
