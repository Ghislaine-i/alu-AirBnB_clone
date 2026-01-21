#!/usr/bin/python3
"""
This module defines the Amenity class.

The Amenity class inherits from BaseModel and represents an amenity in the
AirBnB clone application.
"""
from models.base_model import BaseModel


class Amenity(BaseModel):
    """
    Amenity class that inherits from BaseModel.

    Attributes:
        name (str): The name of the amenity.
    """

    name = ""