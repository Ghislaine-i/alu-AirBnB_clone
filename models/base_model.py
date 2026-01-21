#!/usr/bin/python3
"""
This module defines the BaseModel class.

The BaseModel class serves as the base class for all models in the AirBnB
clone project. It defines common attributes and methods that will be
inherited by other classes.
"""
import uuid
from datetime import datetime


class BaseModel:
    """
    BaseModel class that defines all common attributes/methods for other
    classes.

    Attributes:
        id (str): Unique identifier for each instance.
        created_at (datetime): The datetime when an instance is created.
        updated_at (datetime): The datetime when an instance is last updated.
    """

    def __init__(self, *args, **kwargs):
        """
        Initialize a new BaseModel instance.

        Args:
            *args: Variable length argument list (not used).
            **kwargs: Arbitrary keyword arguments. If provided, the instance
                     attributes are set from the dictionary.
        """
        if kwargs:
            for key, value in kwargs.items():
                if key != '__class__':
                    if key in ['created_at', 'updated_at']:
                        setattr(self, key, datetime.fromisoformat(value))
                    else:
                        setattr(self, key, value)
        else:
            self.id = str(uuid.uuid4())
            self.created_at = datetime.now()
            self.updated_at = datetime.now()
            from models import storage
            storage.new(self)

    def __str__(self):
        """
        Return a string representation of the BaseModel instance.

        Returns:
            str: String in format [<class name>] (<self.id>) <self.__dict__>
        """
        return "[{}] ({}) {}".format(
            self.__class__.__name__,
            self.id,
            self.__dict__
        )

    def save(self):
        """
        Update the public instance attribute updated_at with current datetime.

        This method also saves the instance to the storage.
        """
        self.updated_at = datetime.now()
        from models import storage
        storage.save()

    def to_dict(self):
        """
        Return a dictionary containing all keys/values of the instance.

        Returns:
            dict: Dictionary representation of the instance with all
                 attributes and a __class__ key containing the class name.
        """
        obj_dict = self.__dict__.copy()
        obj_dict['__class__'] = self.__class__.__name__
        obj_dict['created_at'] = self.created_at.isoformat()
        obj_dict['updated_at'] = self.updated_at.isoformat()
        return obj_dict