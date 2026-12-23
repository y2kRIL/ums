from fastapi import APIRouter
from fastapi import Query, Path, Body

from src.schemas.learn_schemas import WindowSetting

router = APIRouter()

@router.post(path='/custom-serializer/')
def custom_serializer(input_data: dict = Body(title='request data',
                                              description='post request body data',
                                              deprecated=False)):
    
    # De-serialization (Loading post request incoming body data into pydantic model instance/object.)
    ws = WindowSetting.model_validate(input_data)

    # Serialization
    serialized_data = ws.model_dump_json(indent=2)
    return {
        "serialized_data": serialized_data
    }
