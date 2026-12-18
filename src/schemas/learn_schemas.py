from pydantic import BaseModel, ConfigDict, field_serializer, Field
from pydantic.alias_generators import to_camel

# Custom Serializers
class WindowSetting(BaseModel):
    window_length: float
    window_width: float
    dark_mode: bool

    model_config = ConfigDict(
        alias_generator=to_camel,   # To Generate Aliases auto-matically from field names.
    )

    # Custom serializer
    @field_serializer('dark_mode', when_used='unless-none')
    def serialize_dark_mode(self, value):
        if value:
            return 'ON'
        return 'OFF'

# ws_data_json = '''{
#     "windowLength": 10.5,
#     "windowWidth": 12.5,
#     "darkMode": true
# }'''

# # De-serialization
# ws1 = WindowSetting.model_validate_json(ws_data_json)

# # Serialization
# serialized_data = ws1.model_dump()
# print(serialized_data)