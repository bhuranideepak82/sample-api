from pydantic import BaseModel, Field


class StatePopulation(BaseModel):
    state: str = Field(..., description="State or district name")
    population: int = Field(..., ge=0, description="Estimated population")
