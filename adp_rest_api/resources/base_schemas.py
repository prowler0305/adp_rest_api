from marshmallow import Schema, fields, post_dump, INCLUDE
import json


class CommonRequestParamsSchema(object):
    """
    This class contains any common request fields that are available to an endpoint. Keep reading for information
    about each individual field.

    `internal_only`:
        WARNING!!!!!!!!!!
        ARGUMENT IS ONLY TO BE USED BY THE INTERNAL COMPONENTS OF THE PLATFORM AND SHOULD NEVER BE GIVEN OUT OR
        DOCUMENTED IN ANY GENERAL USER DOCUMENTATION UNDER ANY CIRCUMSTANCES. CARE SHOULD EVEN BE TAKEN NOT TO EXPOSE
        THIS TO GENERAL PUBLIC EVEN IN DEBUGGING, WORKING, TRAINING, AND DEMOS SESSIONS.

        Field argument that allows the internal components when calling the REST API to retrieve any full set of data or
        parts where as the general use of the same REST API endpoint filters out any information that is
        considered to be sensitive enough not to be shared.

        Default: `False`

    `verbose`:
        Field argument that can be used to indicate how much information is returned as part of a REST API response.

        In most cases this indicates if nested structures that are related to foreign key relationships are returned as
        part of a definitions retrieval when it is applicable.

        Default: `False`
    """
    internal_only = fields.Boolean(load_default=False)
    verbose = fields.Boolean(load_default=False)
    sort_descending = fields.Boolean(load_default=False, load_only=True)


class BaseSchema(Schema):
    # Custom options
    __envelope__ = {"single": None, "many": None}

    def get_envelope_key(self, many) -> str:
        """Helper to get the envelope key."""
        key = self.__envelope__["many"] if many else self.__envelope__["single"]
        assert key is not None, "Envelope key undefined"
        return key

    @post_dump(pass_many=True)
    def wrap_with_envelope(self, data, many, **kwargs):
        key = self.get_envelope_key(many)
        return {key: data}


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


class PaginationSchema(Schema):
    class Meta:
        ordered = True
        unknown = INCLUDE
    has_next = fields.Boolean(dump_only=True)
    has_prev = fields.Boolean(dump_only=True)
    next_num = fields.Integer(dump_only=True)
    page = fields.Integer(dump_only=True)
    pages = fields.Integer(dump_only=True)
    per_page = fields.Integer(dump_only=True)
    prev_num = fields.Integer(dump_only=True)
    total = fields.Integer(dump_only=True)