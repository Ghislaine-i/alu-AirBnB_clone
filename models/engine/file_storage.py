#!/usr/bin/python3
"""
This module defines the FileStorage class.

The FileStorage class handles serialization of instances to a JSON file
and deserialization of JSON file to instances.
"""
import json
import os


class FileStorage:
    """
    FileStorage class for serializing instances to JSON file and
    deserializing JSON file to instances.

    Attributes:
        __file_path (str): Path to the JSON file.
        __objects (dict): Dictionary storing all objects by <class name>.id
    """

    __file_path = "file.json"
    __objects = {}

    def all(self):
        """
        Return the dictionary __objects.

        Returns:
            dict: Dictionary containing all stored objects.
        """
        return self.__objects

    def new(self, obj):
        """
        Set in __objects the obj with key <obj class name>.id

        Args:
            obj: Object instance to be stored.
        """
        key = "{}.{}".format(obj.__class__.__name__, obj.id)
        self.__objects[key] = obj

    def save(self):
        """
        Serialize __objects to the JSON file (path: __file_path).
        """
        obj_dict = {}
        for key, obj in self.__objects.items():
            obj_dict[key] = obj.to_dict()
        with open(self.__file_path, 'w', encoding='utf-8') as f:
            json.dump(obj_dict, f)

    def reload(self):
        """
        Deserialize the JSON file to __objects.

        Only if the JSON file (__file_path) exists; otherwise, do nothing.
        If the file doesn't exist, no exception is raised.
        """
        if os.path.exists(self.__file_path):
            try:
                with open(self.__file_path, 'r', encoding='utf-8') as f:
                    obj_dict = json.load(f)
                    from models.base_model import BaseModel
                    from models.user import User
                    from models.state import State
                    from models.city import City
                    from models.amenity import Amenity
                    from models.place import Place
                    from models.review import Review

                    classes = {
                        'BaseModel': BaseModel,
                        'User': User,
                        'State': State,
                        'City': City,
                        'Amenity': Amenity,
                        'Place': Place,
                        'Review': Review
                    }

                    for key, value in obj_dict.items():
                        class_name = value['__class__']
                        if class_name in classes:
                            self.__objects[key] = classes[class_name](**value)
            except Exception:
                pass