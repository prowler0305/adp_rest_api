import json

from flask import current_app as platform_api
from typing import Union, List, Any

from marshmallow import fields, ValidationError


class DelimitedListField(fields.List):
    """
    Subclass of marshmallow fields.List to handle input arguments as a list() obj when specified as a comma separate list
    """

    def __init__(self, cls_or_instance: Union[fields.Field, type], **kwargs):
        super().__init__(cls_or_instance, **kwargs)

    def _deserialize(self, value, attr, data, **kwargs) -> List[Any]:
        try:
            value_as_list = value.split(",")
            return super()._deserialize(value_as_list, attr, data, **kwargs)
        except AttributeError:
            platform_api.logger.exception(f"Following Exception occurred trying to split field {attr} value of {value} "
                                          f"into a list")
            raise ValidationError(f"{attr} is not a delimited list it has a non string value {value}.")


class ResponseJSON(fields.Field):
    """
    This class is intended to provide a mechanism to convert data that has been stored with json.dumps back into a dictionary when retrieved via rest api.
    """

    # def __init__(self, indent = None, **kwargs) -> None:
    #     super().__init__(**kwargs)
    #     # Allow this to be None. It may be set later in the ``_serialize``
    #     # or ``_deserialize`` methods. This allows a Schema to dynamically set the
    #     # indent, e.g. from a Meta option
    #     self.indent = indent

    # def _deserialize(self, value, attr, data, **kwargs):
    #     """
    #     _deserialize is called on marshmallow load side (input information from request)
    #     For now this implementation if called assumes that the JSON type object is already a dictionary
    #     and needs to be made into a pretty string. (mostly pointless but included for possible future use? maybe
    #     relevant for "post" endpoints where the input string can be coerced with specific indent values)
    #     :param value: contains the value to be deserialized
    #     :param attr: The attribute or key on the data object to be serialized
    #     :param data: The raw input data.
    #     :param kwargs:
    #     :return:
    #     """
    #     if value:
    #         if isinstance(value, dict):
    #             try:
    #                 return json.dumps(value, indent=self.indent)
    #             except ValueError:
    #                 return None
    #         elif isinstance(value, str):
    #             try:
    #                 return json.dumps(json.loads(value), indent=self.indent)
    #             except ValueError:
    #                 return value
    #         return value
    #     return None

    def _serialize(self, value, attr, obj, **kwargs):
        """
        _serialize is called for the "dump" side in the rest api framework. Unlike the typical usage pattern of a
        serialize method that would dump a Python dictionary to a JSON formatted string, this method does the opposite
        due to the fact that the FLASK framework via the jsonify() method used to dump a response payload to a JSON
        formatted string in order to create a RESPONSE object would end up double serializing the JSON string. Making it
        difficult for the receiving client to be able to take that fields value and deserialize it on their end if needed.

        :param value: contains the raw data from the table
        :param attr: The attribute or key on the obj object to be serialized
        :param obj: contains the object that value was pulled from
        :param kwargs:
        :return:
        """
        if value:
            try:
                return json.loads(value)
            except ValueError:
                return value
        return None
