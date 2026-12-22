from pydantic import BaseModel, Field

class SelectCountryRequest(BaseModel):
    country_code: str = Field(min_length=2, max_length=2, pattern=r"^[A-Za-z]{2}$")
