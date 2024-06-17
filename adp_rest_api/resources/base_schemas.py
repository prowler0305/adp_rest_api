from marshmallow import Schema, fields, post_dump


class RequestPathParamsSchema(Schema):
    pass


class RequestBodyParamsSchema(Schema):
    pass


class RequestQueryParamsSchema(Schema):
    pass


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
