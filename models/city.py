#!/usr/bin/python3
"""
This module defines the City class.

The City class inherits from BaseModel and represents a city in the
AirBnB clone application.
"""
from models.base_model import BaseModel


class City(BaseModel):
    """
    City class that inherits from BaseModel.

    Attributes:
        state_id (str): The state id (references State.id).
        name (str): The name of the city.
    """

    state_id = ""
    name = ""