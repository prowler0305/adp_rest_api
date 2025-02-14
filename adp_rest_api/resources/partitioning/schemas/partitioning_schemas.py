from marshmallow import Schema, EXCLUDE, fields

from adp_rest_api.app_helpers import custom_fields
from adp_rest_api.constants import DATETIME_FORMAT
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema

UNIT_CHOICES = dict(hours='hours', days='days', months='months', years='years')
PARTITION_STRATEGY_CHOICES = ['range-date', 'list']




class PartitioningPolicySchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE

    partition_policy_id = fields.Integer()
    extension_quantity = fields.Integer(dump_only=True)
    extension_size = fields.Integer(dump_only=True)
    extension_unit = fields.String(dump_only=True)
    retention_quantity = fields.Integer(dump_only=True)
    retention_unit = fields.String(dump_only=True)
    schema_name = fields.String(dump_only=True)
    table_name = fields.String()
    table_name_regex = fields.String(load_only=True)
    partition_name = fields.String(dump_only=True)
    partition_name_regex = fields.String(load_only=True)
    partition_column_name = fields.String(dump_only=True)
    partition_name_template = fields.String(dump_only=True)
    partition_date_format = fields.String(dump_only=True)
    subpartition_column_name = fields.String(dump_only=True)
    subpartition_name_template = fields.String(dump_only=True)
    subpartition_date_format = fields.String(dump_only=True)
    partition_db_date_trunc_format = fields.String(dump_only=True)
    partition_strategy = fields.String(dump_only=True)
    subpartition_db_date_trunc_format = fields.String(dump_only=True)
    subpartition_strategy = fields.String(dump_only=True)
    update_by_email_addr = fields.String(dump_only=True)
    rec_create_date = fields.String(dump_only=True)
    last_update_date = fields.String(dump_only=True)
    policy_parameters_json = fields.String(dump_only=True)


class PartitioningPoliciesPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(PartitioningPolicySchemaBase))


class SinglePartitioningPolicySchema(CommonRequestParamsSchema, Schema):
    """
    This schema should never be altered to change anything about the existing field(s) or add new schema fields as this
    class is inherited by other classes below. It provides as a consistent schema where the only field needed is
    partition_policy_id that is required and uses a OneOf() validator against the list of IDs currently in the table.

    If a new schema is being created that fits the above-mentioned needs only then this class can be inherited from. If
    changes to existing field parameters or additionally fields are needed then a new Schema class should be defined.
    """
    partition_policy_id = fields.Integer(required=True)


class PartitioningPoliciesSchema(PartitioningPolicySchemaBase):
    partition_policy_id = fields.String(load_only=True)
