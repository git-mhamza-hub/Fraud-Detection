from pydantic import BaseModel, Field, computed_field, ConfigDict
from enum import Enum
from typing import Annotated

class BinaryFloatEnum(float, Enum):
    ZERO = 0.0
    ONE = 1.0

class HourOfDayEnum(float, Enum):
    MORNING = 1.0
    AFTERNOON = 2.0
    EVENING = 3.0

class DeviceTypeEnum(float, Enum):
    MOBILE = 0.0
    DESKTOP = 1.0
    TABLET = 2.0


class UserValidation(BaseModel):

    # model_config = ConfigDict(use_enum_values=True)

    transaction_amount: Annotated[float, Field(..., ge=1.0, lt=296.32, description='Monetary value of the transaction. High values increase fraud probability.', examples=[190.63])]
    hour_of_day: Annotated[HourOfDayEnum, Field(...,description='Time categorized as 1 (Morning), 2 (Afternoon), or 3 (Evening).', examples=[HourOfDayEnum.MORNING.value])]
    is_weekend: Annotated[BinaryFloatEnum, Field(..., description='1 if the transaction occurred on a weekend, 0 otherwise.', examples=[BinaryFloatEnum.ONE.value])]
    num_items: Annotated[float, Field(...,ge=0.0, le=13.0, description='Total number of items purchased in the transaction.', examples=[1.0])]
    customer_age: Annotated[float, Field(..., ge=18.0, le=80.0, description='Age of the customer (18-80 years).', examples=[39.14])]
    prev_transactions: Annotated[float, Field(..., ge=0.0, le=40.0, description='Historical count of transactions made by this customer.', examples=[19.01])]
    distance_from_home: Annotated[float, Field(..., ge=0.0043, le=224.7, description="Distance in km from the customer's registered address.", examples=[41.1])]
    device_type: Annotated[DeviceTypeEnum, Field(..., description='Device used: 0 (Mobile), 1 (Desktop), 2 (Tablet).', examples=[DeviceTypeEnum.DESKTOP.value])]
    network_quality: Annotated[float, Field(..., ge=0.48, le=100.0, description='Signal strength indicator (0-100) at the time of purchase.', examples=[77.47])]
    is_first_transaction: Annotated[BinaryFloatEnum, Field(..., description="1 if this is the customer's first purchase.", examples=[BinaryFloatEnum.ONE.value])]
    store_type: Annotated[BinaryFloatEnum, Field(..., description="0 for Online transactions, 1 for In-store.", examples=[BinaryFloatEnum.ONE.value])]
    velocity_score: Annotated[float, Field(..., ge=-1.85, le=12.66, description='A calculated metric representing transaction frequency/speed.', examples=[4.94])]

    @computed_field
    @property 
    def distance_amount_transaction(self) -> float:
        result = (self.transaction_amount)*(self.distance_from_home)

        return result
