#!/usr/bin/python3
"""
This module defines the State class.

The State class inherits from BaseModel and represents a state in the
AirBnB clone application.
"""
from models.base_model import BaseModel


class State(BaseModel):
    """
    State class that inherits from BaseModel.

    Attributes:
        name (str): The name of the state.
    """

    name = ""