from marshmallow import EXCLUDE, Schema, fields
from marshmallow.validate import OneOf

from adp_rest_api.models import ConnectionDefinition


class ConnectionDefinitionSchema(Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    # conn_id = fields.Integer(required=True, validate=OneOf(choices=[connection_def.conn_id for connection_def in ConnectionDefinition.query.all()]))
