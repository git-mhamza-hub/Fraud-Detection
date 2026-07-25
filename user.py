from fastapi.routing import APIRouter
from schema.models import UserValidation
from fastapi.requests import Request
from dependencies import predict_output
from fastapi.responses import JSONResponse

router = APIRouter(
    prefix='/user',
    tags=['User']
)

@router.post('/predict')
def predict(data: UserValidation, request: Request):
    # input_df = {
    #     'transaction_amount': data.transaction_amount, 
    #     'hour_of_day':	data.hour_of_day,
    #     'is_weekend': data.is_weekend,	
    #     'num_items'	: data.num_items,
    #     'customer_age': data.customer_age,	
    #     'prev_transactions'	: data.prev_transactions,
    #     'distance_from_home': data.distance_from_home,	
    #     'device_type': data.device_type,
    #     'network_quality': data.network_quality,
    #     'is_first_transaction': data.is_first_transaction,
    #     'store_type': data.store_type,
    #     'velocity_score': data.velocity_score,
    #     'distance_amount_transaction': data.distance_amount_transaction
    # } 
    # So much manual work instead use this technique -> .model_dump():

    input_df = data.model_dump()
    # Sometimes if we pass a dictionary to the dependencies file, the resulting dictionary completely drops the computed field.Consequently, when pandas builds the DataFrame, that specific column name is absent, causing the scikit-learn pipeline to throw a 500 error because a key feature used during training is missing. so if any error occur showing column is missing and that is actaully a computed_field feature then include that explicitly like this: 
    # Use this to force Pydantic to include your @computed_field in the dictionary output:
    # data_dict = payload.model_dump(context={"include_computed": True})

    try:
        prediction = predict_output(input_df, request)

        return JSONResponse(status_code=200, content={'precition': prediction})
    except Exception as e:
        return JSONResponse(status_code=500, content={'error': str(e)})