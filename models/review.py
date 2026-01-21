#!/usr/bin/python3
"""
This module defines the Review class.

The Review class inherits from BaseModel and represents a review in the
AirBnB clone application.
"""
from models.base_model import BaseModel


class Review(BaseModel):
    """
    Review class that inherits from BaseModel.

    Attributes:
        place_id (str): The place id (references Place.id).
        user_id (str): The user id (references User.id).
        text (str): The review text.
    """

    place_id = ""
    user_id = ""
    text = ""