import textwrap
from datetime import datetime

from flask import current_app as adp_rest_api
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.dialects import oracle
from sqlalchemy.ext.compiler import compiles
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql.ddl import CreateTable

db = SQLAlchemy()


@compiles(CreateTable, "oracle")
def _add_suffixes(element, compiler, **kw):
    text = compiler.visit_create_table(element, **kw)
    if "oracle_partition" in element.element.info:
        text += textwrap.dedent(
            element.element.info["oracle_partition"]).strip()
    return text


# class ConnectionDefinition(db.Model):
#     conn_id = db.Column(db.BigInteger, server_default=db.text('conn_def_pk_seq.nextval'), primary_key=True,
#                         comment='Automatically Generated Key')
#     connection_name = db.Column(db.String(256), nullable=False, comment='Connection Definition Name')
#     conn_type_id = db.Column(db.BigInteger, db.ForeignKey("connection_type.conn_type_id"), nullable=False,
#                              comment="Connection Type ID Key")
#     conn_status = db.Column(db.String(30), nullable=False,
#                             comment='Connection definition status - limited to one of Defined, Approved, Suspended')
#     host = db.Column(db.String(2048), comment='Host name or host:port list for kafka')  # INFO: use for existence query
#     port = db.Column(db.String(5), comment='Port for connection')  # INFO: use for existence query
#     service = db.Column(db.String(256), comment='Service/db name for connection')  # INFO: use for existence query
#     schema = db.Column(db.String(256), comment='Schema for connection')  # INFO: use for existence query
#     realm = db.Column(db.String(256), comment='Kerberos Realm for connection')  # INFO: use for existence query
#     fqdn = db.Column(db.String(256), comment='Kerberos FQDN for connection')  # INFO: use for existence query
#     principal = db.Column(db.String(256), comment='Kerberos principal for connection')  # INFO: use for existence query
#     keytab_env = db.Column(db.String(256), comment='Environment variable containing keytab')
#     keytab_path_env = db.Column(db.String(1024), comment='Environment variable containing path to keytab file')
#     user_env = db.Column(db.String(256), comment='Environment variable with username')
#     pass_env = db.Column(db.String(256), comment='Environment variable with password ')
#     topiclist = db.Column(db.String(2048),
#                           comment='Comma separated list of kafka topics for connection')  # INFO: use for existence query
#     owner_email_addr = db.Column(db.String(4000),
#                                  comment='Email address to contact regarding this definition use comma to separate addresses')
#     supported_by_email_addr = db.Column(db.String(4000),
#                                         comment='Email address to contact regarding this definition use comma to separate addresses')
#     runerr_alert_email_addr = db.Column(db.String(4000),
#                                         comment='Email Address/List to ccntact for runtime errors with this connection, use comma to separate addresses')
#     connection_parameters_json = db.Column(db.CLOB(),
#                                            comment='JSON Parseable parameter structure - Look at yaml for the connection_ID for expected values')
#     connection_notes = db.Column(db.CLOB(), comment='Use to provide documentation for this definition')
#     conn_settings_json = db.Column(db.CLOB(),
#                                    comment='Placeholder to allow connection level settings to override driver based default settings')
#     rec_create_date = db.Column(db.DateTime(), comment='Should be set to timestamp record is created and NEVER changed')
#     last_update_date = db.Column(db.DateTime(),
#                                  comment='Should be updated anytime a change is made to any element in the record.  Should match rec_create_date until first change is saved.')
#     update_by_email_addr = db.Column(db.String(4000),
#                                      comment='Email address to contact regarding this definition use comma to separate addresses')
#     adp_def = db.relationship("AdpDetectionDefinitions", backref="connection_def", lazy=True)
#     __table_args__ = (db.CheckConstraint("CONN_SETTINGS_JSON IS JSON", name="conn_settings_is_json"),
#                       db.CheckConstraint("CONNECTION_PARAMETERS_JSON IS JSON", name="connection_parameters_is_json"),
#                       db.PrimaryKeyConstraint(name="connection_definition_idx_pk"),)
#
#     def __init__(self, connection_name, conn_type_id, conn_status, owner_email_addr, runerr_alert_email_addr,
#                  update_by_email_addr, rec_create_date, host=None, port=None, service=None, schema=None, realm=None,
#                  fqdn=None, principal=None, keytab_env=None, keytab_path_env=None, user_env=None, pass_env=None,
#                  topiclist=None, connection_parameters_json=None, connection_notes=None,
#                  conn_settings_json=None, last_update_date=datetime.utcnow(),
#                  supported_by_email_addr=None):
#         self.update_by_email_addr = update_by_email_addr
#         self.connection_name = connection_name,
#         self.conn_type_id = conn_type_id,
#         self.conn_status = conn_status,
#         self.owner_email_addr = owner_email_addr,
#         self.runerr_alert_email_addr = runerr_alert_email_addr
#         self.host = host
#         self.port = port
#         self.service = service
#         self.schema = schema
#         self.realm = realm
#         self.fqdn = fqdn
#         self.principal = principal
#         self.keytab_env = keytab_env
#         self.keytab_path_env = keytab_path_env
#         self.user_env = user_env
#         self.pass_env = pass_env
#         self.topiclist = topiclist
#         self.connection_parameters_json = connection_parameters_json
#         self.connection_notes = connection_notes
#         self.conn_settings_json = conn_settings_json
#         self.rec_create_date = rec_create_date
#         self.last_update_date = last_update_date
#         self.supported_by_email_addr = supported_by_email_addr


# class ConnectionType(db.Model):
#     conn_type_id = db.Column(db.BigInteger, server_default=db.text('conn_type_pk_seq.nextval'), primary_key=True,
#                              comment='Automatically generated key')
#     conn_type_name = db.Column(db.String(256), nullable=False, comment='Connection type name')
#     conn_type_status = db.Column(db.String(30), comment='Connection type status one of Defined, Approved, Suspended')
#     driver = db.Column(db.String(2048),
#                        comment='Driver db.String used to build jdbc connections (if required usually will be a dot notation class name in the jdbc jar files, pure sqlalchemy connections should not require this as it is part of url_template)')
#     url_template = db.Column(db.String(2048),
#                              comment='Connection template url with brace pairs for variable substitution')
#     conn_variable_list = db.Column(db.String(2048),
#                                    comment='Comma separated list of variables used in template in order of replacement')
#     conn_type_parameters_json = db.Column(db.CLOB(),
#                                           comment='JSON Parseable parameter structure - Look at yaml for the conn_type_ID for expected values')
#     owner_email_addr = db.Column(db.String(4000),
#                                  comment='Email address to contact regarding this connection type use comma to separate addresses')
#     supported_by_email_addr = db.Column(db.String(4000),
#                                         comment='Email address to contact regarding this definition use comma to separate addresses')
#     conn_type_notes = db.Column(db.CLOB(), comment='Use to provide documentation for this connection type')
#     update_by_email_addr = db.Column(db.String(4000),
#                                      comment='Email address to contact regarding this definition use comma to separate addresses')
#     rec_create_date = db.Column(db.DateTime(), comment='Should be set to timestamp record is created and NEVER changed')
#     last_update_date = db.Column(db.DateTime(),
#                                  comment='Should be updated anytime a change is made to any element in the record.  Should match rec_create_date until first change is saved.')
#     pipeline_uri_template = db.Column(db.String(256),
#                                       comment='Contains a template that reference the appropriate pipeline service in the platform via the correct internal service route')
#     connection_definition = db.relationship(ConnectionDefinition, backref="connection_type", lazy=True)
#     __table_args__ = (db.CheckConstraint("CONN_TYPE_PARAMETERS_JSON IS JSON", name="conn_type_parameters_is_json"),
#                       db.PrimaryKeyConstraint(name="connection_type_idx_pk"),)
#
#     def __init__(self, conn_type_name, conn_type_status, owner_email_addr, rec_create_date, pipeline_uri_template,
#                  driver=None, url_template=None, conn_variable_list=None, conn_type_parameters_json=None,
#                  supported_by_email_addr=None, update_by_email_addr=None,
#                  conn_type_notes=None, last_update_date=datetime.utcnow()):
#         self.last_update_date = last_update_date
#         self.conn_type_notes = conn_type_notes
#         self.conn_type_parameters_json = conn_type_parameters_json
#         self.conn_variable_list = conn_variable_list
#         self.url_template = url_template
#         self.pipeline_uri_template = pipeline_uri_template
#         self.driver = driver
#         self.rec_create_date = rec_create_date
#         self.owner_email_addr = owner_email_addr
#         self.conn_type_status = conn_type_status
#         self.conn_type_name = conn_type_name
#         self.supported_by_email_addr = supported_by_email_addr
#         self.update_by_email_addr = update_by_email_addr


# class AdpStatus(db.Model):
#     adp_status = db.Column(db.String(30), primary_key=True, comment='Used as foreign key in adp_definition')
#     scheduling_parameters_json = db.Column(db.CLOB(), nullable=False,
#                                            comment='Must be valid parsable JSON provides values to airflow scheduler for Dynamic DAG creation')
#     status_parameters_json = db.Column(db.CLOB(), comment='Must be valid Parsable JSON')
#     roles_json = db.Column(db.CLOB(), comment='Must be valid parsable JSON used by role enforcement  parameters')
#     data_quality_parameters_json = db.Column(db.CLOB(), comment='Must be valid Parsable JSON')
#     promotion_parameters_json = db.Column(db.CLOB(), comment='Must be valid Parsable JSON')
#     status_is_protected = db.Column(db.String(5),
#                                     comment='When Y user should be in the rolekey that is associated with ad role that allows access to CPNI/PII data')
#     update_by_email_addr = db.Column(db.String(4000), nullable=False,
#                                      comment='Email address to contact regarding this definition use comma to separate addresses')
#     rec_create_date = db.Column(db.DateTime(), comment='Should be set to timestamp record is created and NEVER changed')
#     last_update_date = db.Column(db.DateTime(),
#                                  comment='Should be updated anytime a change is made to any element in the record.  Should match rec_create_date until first change is saved.')
#     adp_definition = db.relationship("AdpDetectionDefinitions", backref="adp_status_detail", lazy=True)
#     __table_args__ = (db.CheckConstraint("SCHEDULING_PARAMETERS_JSON IS JSON", name="scheduling_parameters_is_json"),
#                       db.CheckConstraint("STATUS_PARAMETERS_JSON IS JSON", name="status_parameters_is_json"),
#                       db.CheckConstraint("ROLES_JSON IS JSON", name="roles_is_json"),
#                       db.CheckConstraint("DATA_QUALITY_PARAMETERS_JSON IS JSON",
#                                          name="data_quality_parameters_is_json"),
#                       db.CheckConstraint("PROMOTION_PARAMETERS_JSON IS JSON", name="promotion_parameters_is_json"),
#                       db.PrimaryKeyConstraint(name="adp_status_idx_pk"),)
#
#     def __init__(self, adp_status, scheduling_parameters_json, supported_by_email_json, owner_email_json,
#                  status_parameters_json=None, roles_json=None, data_quality_parameters_json=None,
#                  promotion_parameters_json=None, status_is_protected=False, update_by_email_addr=None,
#                  rec_create_date=datetime.utcnow(), last_update_date=datetime.utcnow()):
#         self.adp_status = adp_status
#         self.scheduling_parameters_json = scheduling_parameters_json
#         self.supported_by_email_json = supported_by_email_json
#         self.owner_email_json = owner_email_json
#         self.status_parameters_json = status_parameters_json
#         self.roles_json = roles_json
#         self.data_quality_parameters_json = data_quality_parameters_json
#         self.promotion_parameters_json = promotion_parameters_json
#         self.status_is_protected = status_is_protected
#         self.update_by_email_addr = update_by_email_addr
#         self.last_update_date = last_update_date
#         self.rec_create_date = rec_create_date
#

class PartitionPolicy(db.Model):
    partition_policy_id = db.Column(db.BigInteger, server_default=db.text('part_policy_pk_seq.nextval'),
                                    primary_key=True, comment='Automatically Generated Key')
    schema_name = db.Column(db.String(30), nullable=False, comment='Schema of table needing retention enforcement')
    table_name = db.Column(db.String(30), nullable=False, comment='Table needing retention enforcement')
    partition_name = db.Column(db.String(30), nullable=True,
                               comment='Partition Name when using list type primary partitioning')
    partition_column_name = db.Column(db.String(30), nullable=False, comment='Column Used for partition')
    partition_name_template = db.Column(db.String(30), nullable=False, comment='Partition Name Template')
    partition_date_format = db.Column(db.String(30), nullable=True,
                                      comment='Python date format syntax - Do not set if partition is not associated with date/range partition type')
    subpartition_column_name = db.Column(db.String(30), nullable=True, comment='Column Used for subpartition - ')
    subpartition_name_template = db.Column(db.String(60), nullable=True,
                                           comment='Subpartition Name Template - use python{varname} syntax-supported ')
    subpartition_date_format = db.Column(db.String(30), nullable=True,
                                         comment='Python date format syntax - Do not set if subpartition is not associated with date/range partition type')
    extension_unit = db.Column(db.String(30), nullable=False,
                               comment='Text for plural time type values limited to hours,days,weeks,months - If hours used, then ensure that relevant date_format/name_templates value includes hour level labeling')
    extension_size = db.Column(db.BigInteger, nullable=False,
                               comment='Normally recommend using 1, but could use larger value to have multiple units per partition')
    extension_quantity = db.Column(db.BigInteger, nullable=False,
                                   comment='Number of extension_units to extend partition by, this quantity is a multiplier of the extension_size - allows for multiple extension units in each partition')
    retention_unit = db.Column(db.String(30), nullable=False,
                               comment='Text for plural time type values limited to hours,days,weeks,months, Should never be smaller unit that what is used for extension_unit')
    retention_quantity = db.Column(db.BigInteger, nullable=False, comment='Max Number of retention_units to retain')
    rec_create_date = db.Column(db.DateTime(), nullable=False, comment='Date policy instance created')
    last_update_date = db.Column(db.DateTime(), nullable=False, comment='Most Recent Date policy instance was updated')
    update_by_email_addr = db.Column(db.String(4000),
                                     comment='Email address to contact regarding this definition use comma to separate addresses')
    partition_strategy = db.Column(db.String(30), nullable=True,
                                   comment='Partitioning strategy - valid options are list,range,range_date')
    subpartition_strategy = db.Column(db.String(30), nullable=True,
                                      comment='SubPartitioning strategy - valid options are list,range,range_date')
    partition_db_date_trunc_format = db.Column(db.String(20), nullable=True,
                                               comment='Format String used by partitioned table backend database for ensuring logical start/stop timestamps for partitioning, only populate when partition_strategy is range_date.  Recommend never using smaller time granularity than hourly')
    subpartition_db_date_trunc_format = db.Column(db.String(20), nullable=True,
                                                  comment='Format String used by partitioned table backend database for ensuring logical start/stop timestamps for partitioning, only populate when subpartition_strategy is range_date.  Recommend never using smaller time granularity than hourly')
    policy_parameters_json = db.Column(db.CLOB(), nullable=True, comment='JSON Parseable parameter structure.')
    __table_args__ = (db.CheckConstraint("POLICY_PARAMETERS_JSON IS JSON", name="policy_parameters_is_json"),
                      db.PrimaryKeyConstraint(name="partition_policy_idx_pk"),)

    def __init__(self, schema_name, table_name, partition_column_name, partition_name_template, extension_unit,
                 extension_size, extension_quantity, retention_unit, retention_quantity, partition_name=None,
                 partition_date_format=None, subpartition_column_name=None, subpartition_name_template=None,
                 subpartition_date_format=None, last_update_date=datetime.utcnow(), update_by_email_addr=None,
                 partition_strategy=None, subpartition_strategy=None, partition_db_date_trunc_format=None,
                 subpartition_db_date_trunc_format=None, rec_create_date=None, policy_parameters_json=None):
        self.schema_name = schema_name
        self.table_name = table_name
        self.partition_name = partition_name
        self.partition_column_name = partition_column_name
        self.partition_name_template = partition_name_template
        self.partition_date_format = partition_date_format
        self.subpartition_column_name = subpartition_column_name
        self.subpartition_name_template = subpartition_name_template
        self.subpartition_date_format = subpartition_date_format
        self.extension_unit = extension_unit
        self.extension_size = extension_size
        self.extension_quantity = extension_quantity
        self.retention_unit = retention_unit
        self.retention_quantity = retention_quantity
        if rec_create_date is None:
            self.rec_create_date = datetime.utcnow()
        else:
            self.rec_create_date = rec_create_date
        self.last_update_date = last_update_date
        self.update_by_email_addr = update_by_email_addr
        self.partition_strategy = partition_strategy
        self.subpartition_strategy = subpartition_strategy
        self.partition_db_date_trunc_format = partition_db_date_trunc_format
        self.subpartition_db_date_trunc_format = subpartition_db_date_trunc_format
        self.policy_parameters_json = policy_parameters_json

    def __str__(self):
        object_str = f"{self.__class__.__name__}("
        list_o_attrs = list()
        for k, v in self.__dict__.items():
            if not k.startswith("_"):
                list_o_attrs.append(f"{k}={v}")
        return f"{object_str}{', '.join(list_o_attrs)})"

    def __repr__(self):
        return self.__str__()


class AdpDetectionDefinitions(db.Model):
    detection_id = db.Column(db.BigInteger, server_default=db.text('adp_def_pk_seq.nextval'), primary_key=True,
                             comment='Automatically Generated Key')
    detection_name = db.Column(db.String(256), nullable=False, comment='Adp Definition Name')
    # WARNING: Doesn't exist yet. -> adp_status = db.Column(db.String(30), db.ForeignKey(AdpStatus.adp_status), nullable=False, comment='Adp definition status - Connection definition status - limited to items configured in adp_status table')
    baseline_parameters_json = db.Column(db.CLOB(),
                                             comment='JSON Parseable parameter structure for baseline - Look at yaml for the detection_methodology for expected values')  # INFO: use for existence query
    # WARNING: Doesn't exist yet. -> baseline_time_agg_json = db.Column(db.CLOB(), comment='JSON Parseable parameter structure for baseline time agg details - Look at yaml for the detection_methodology for expected values')
    realtime_parameters_json = db.Column(db.CLOB(), comment='JSON Parseable parameter structure for realtime  - Look at yaml for the detection_methodology for expected values')  # INFO: use for existence query
    time_agg_json = db.Column(db.CLOB(), comment='JSON Parseable parameter structure fro realtime time agg details - Look at yaml for the detection_methodology for expected values')  # INFO: use for existence query
    # WARNING: Not implemented yet -> unit_label = db.Column(db.String(64), comment='Unit of Measure associated with the adp')
    methodology_id = db.Column(db.BigInteger, db.ForeignKey("adp_beta.adp_methodology_type.methodology_id"), nullable=False, comment='Foreign Key to ADP build methodology/template')  # INFO: use for existence query
    # WARNING: Not implemented yet -> conn_id = db.Column(db.Integer, db.ForeignKey(ConnectionDefinition.conn_id), comment='Numeric value for the connection to use')
    owner_email_addr = db.Column(db.String(4000),
                                 comment='Email address to contact regarding this definition use comma to separate addresses')
    # WARNING: Not implemented yet -> supported_by_email_addr = db.Column(db.String(4000), comment='Email address to contact regarding this definition use comma to separate addresses')
    # WARNING: Not implemented yet -> runerr_alert_email_addr = db.Column(db.String(4000), comment='Email Address/List to ccntact for runtime errors with this adp, use comma to separate addresses')
    detection_notes = db.Column(db.CLOB(), comment='Use to provide documentation for this definition')
    # WARNING: Not implemented yet -> conn_settings_json = db.Column(db.CLOB(), comment='Use to provide adp level override of connection type or connection parameters that may be required to properly retrieve the specific adp ')
    # WARNING: Not implemented yet -> update_by_email_addr = db.Column(db.String(4000), comment='Email address to contact regarding this definition use comma to separate addresses')
    rec_create_date = db.Column(db.DateTime(), comment='Should be set to timestamp record is created and NEVER changed')
    last_update_date = db.Column(db.DateTime(), comment='Should be updated anytime a change is made to any element in the record except updates to baseline/realtime timeagg json progress tracking fields.  Should match rec_create_date until first change is saved.')
    __table_args__ = (
        db.CheckConstraint("ADP_BASELINE_PARAMETERS_JSON IS JSON", name="adp_baseline_parameters_is_json"),
        db.CheckConstraint("ADP_BASELINE_TIME_AGG_JSON IS JSON", name="adp_baseline_time_agg_is_json"),
        db.CheckConstraint("ADP_REALTIME_PARAMETERS_JSON IS JSON", name="adp_realtime_parameters_is_json"),
        db.CheckConstraint("ADP_REALTIME_TIME_AGG_JSON IS JSON", name="adp_realtime_time_agg_is_json"),
        db.CheckConstraint("ADP_CONN_SETTINGS_JSON IS JSON", name="adp_conn_settings_is_json"),
        db.PrimaryKeyConstraint(name="adp_detection_definition_idx_pk"),
        {"schema": "adp_beta"},)

    def __init__(self, detection_id, adp_methodology_id, detection_name, adp_status, conn_id, owner_email_addr,
                 rec_create_date,
                 adp_baseline_parameters_json=None, adp_baseline_time_agg_json=None, adp_realtime_parameters_json=None,
                 adp_realtime_time_agg_json=None, adp_unit_label=None, supported_by_email_addr=None,
                 runerr_alert_email_addr=None, adp_notes=None, adp_conn_settings_json=None,
                 last_update_date=datetime.utcnow(), update_by_email_addr=None):
        self.detection_id = detection_id
        self.update_by_email_addr = update_by_email_addr
        self.last_update_date = last_update_date
        self.rec_create_date = rec_create_date
        self.adp_conn_settings_json = adp_conn_settings_json
        self.adp_notes = adp_notes
        self.runerr_alert_email_addr = runerr_alert_email_addr
        self.supported_by_email_addr = supported_by_email_addr
        self.adp_unit_label = adp_unit_label
        self.adp_baseline_parameters_json = adp_baseline_parameters_json
        self.adp_baseline_time_agg_json = adp_baseline_time_agg_json
        self.adp_realtime_parameters_json = adp_realtime_parameters_json
        self.adp_realtime_time_agg_json = adp_realtime_time_agg_json
        self.owner_email_addr = owner_email_addr
        self.conn_id = conn_id
        self.adp_status = adp_status
        self.detection_name = detection_name
        self.adp_methodology_id = adp_methodology_id

    def __str__(self):
        object_str = f"{self.__class__.__name__}("
        list_o_attrs = list()
        for k, v in self.__dict__.items():
            if not k.startswith("_"):
                list_o_attrs.append(f"{k}={v}")
        return f"{object_str}{', '.join(list_o_attrs)})"

    def __repr__(self):
        return self.__str__()


class AdpMethodologyType(db.Model):
    methodology_id = db.Column(db.BigInteger, server_default=db.text('adp_meth_pk_seq.nextval'), primary_key=True)
    methodology_name = db.Column(db.String(150), nullable=False, unique=True,
                                 comment="Descriptive name of the Methodology must be unique")  # INFO: use for existence query
    methodology_status = db.Column(db.String(30), nullable=False,
                                   comment="Should be limited to one of Active, Approved, Test, Suspended, Curated, Curated SMA")
    methodology_baseline_query_template = db.Column(db.CLOB(),
                                                    comment='The query template.  Final output of the query template MUST match expected fieldnames and structure for persisting results to adp_results')
    methodology_baseline_json = db.Column(db.String(4000), nullable=False,
                                          comment='Field for persisting methodology specific key:values that would be applied to all executions of the methodology')
    methodology_realtime_query_template = db.Column(db.CLOB(),
                                                    comment='The query template.  Final output of the query template MUST match expected fieldnames and structure for persisting results to adp_results')
    methodology_realtime_json = db.Column(db.String(4000), nullable=False,
                                          comment='Field for persisting methodology specific key:values that would be applied to all executions of the methodology')
    owner_email_addr = db.Column(db.String(4000),
                                 comment='Email address to contact regarding the ownership of this methodology, us comma to separate addresses')
    # supported_by_email_addr = db.Column(db.String(4000),
    #                                     comment='Email address to contact regarding this definition use comma to separate addresses')
    # update_by_email_addr = db.Column(db.String(4000),
    #                                  comment='Email address to contact regarding this definition use comma to separate addresses')
    methodology_notes = db.Column(db.CLOB(), comment='Field for any notes/comments/helpful information/hints etc.')
    rec_create_date = db.Column(db.DateTime(), comment='Should be set to timestamp record is created and NEVER changed')
    last_update_date = db.Column(db.DateTime(),
                                 comment='Should be updated anytime a change is made to any element in the record.  Should match rec_create_date until first change is saved.')
    adp_definition = db.relationship(AdpDetectionDefinitions, backref="methodology_type_detail", lazy=True)
    __table_args__ = (db.CheckConstraint("METHODOLOGY_REAlTIME_JSON IS JSON", name="methodology_realtime_is_json"),
                      db.CheckConstraint("METHODOLOGY_BASELINE_JSON IS JSON", name="methodology_baseline_is_json"),
                      db.PrimaryKeyConstraint(name="methodology_idx_pk"),
                      {"schema": "adp_beta"},)

    def __init__(self, methodology_name, methodology_status, methodology_query_template, owner_email_addr,
                 rec_create_date, supported_by_email_addr=None, methodology_realtime_json=None,
                 methodology_baseline_json=None, methodology_notes=None, last_update_date=datetime.utcnow(),
                 update_by_email_addr=None):
        self.methodology_name = methodology_name
        self.methodology_status = methodology_status
        self.methodology_query_template = methodology_query_template
        self.owner_email_addr = owner_email_addr
        self.rec_create_date = rec_create_date
        self.supported_by_email_addr = supported_by_email_addr
        self.methodology_realtime_json = methodology_realtime_json if methodology_realtime_json is not None else dict()
        self.methodology_baseline_json = methodology_baseline_json if methodology_baseline_json is not None else dict()
        self.methodology_notes = methodology_notes
        self.last_update_date = last_update_date
        self.update_by_email_addr = update_by_email_addr


class AdpMeasurements(db.Model):
    """
    The :param: info with the dictionary content needs to be manually added to the generated :func: create_table() as a
    kwarg, exactly as shown below:

    info={'oracle_partition': '''PARTITION BY RANGE ("REC_CREATE_DATE") (PARTITION P_ADP_MEASUREMENTS_20240201 VALUES LESS THAN (TO_DATE('2024-02-01 00:00:00','YYYY-MM-DD HH24:MI:SS')))'''}
    """
    detection_id = db.Column(db.BigInteger, db.ForeignKey(AdpDetectionDefinitions.detection_id), primary_key=True,
                             nullable=False,
                             comment='Foreign Key tied to adp_definitions')
    time_aggregation = db.Column(db.String(2), primary_key=True, nullable=False, comment='Measurement Time Agg')
    instance_id = db.Column(db.String(15), primary_key=True, nullable=False, comment='Instance ID from microservice')
    measurement_name = db.Column(db.String(256), primary_key=True, nullable=False, comment='Name of the measurement')
    measurement_time = db.Column(db.DateTime(), nullable=False, comment='Timestamp measurement was generated')
    measurement_value = db.Column(oracle.NUMBER(), nullable=False, comment='Value for measurement')
    measurement_type = db.Column(db.String(256), primary_key=True, nullable=False,
                                 comment='Type string for the measurement - e.g. duration/recordcount')
    last_run_utc = db.Column(db.DateTime(), comment='Date/Time used for the processing of this instance')
    rec_create_date = db.Column(db.DateTime(), comment='Record Create Date')
    __table_args__ = (db.PrimaryKeyConstraint(name="adp_measurements_idx_pk"),)

    def __init__(self, detection_id, time_aggregation, instance_id, measurement_time, measurement_name,
                 measurement_value,
                 measurement_type, last_run_utc, rec_create_date):
        self.detection_id = detection_id
        self.time_aggregation = time_aggregation
        self.instance_id = instance_id
        self.measurement_time = measurement_time
        self.measurement_name = measurement_name
        self.measurement_value = measurement_value
        self.measurement_type = measurement_type
        self.last_run_utc = last_run_utc
        if rec_create_date is None:
            self.rec_create_date = datetime.utcnow()
        else:
            self.rec_create_date = rec_create_date


class AdpBaselineResults(db.Model):
    __table_args__ = {"schema": "adp_beta"}
    detection_id = db.Column(db.BigInteger, db.ForeignKey(AdpDetectionDefinitions.detection_id), primary_key=True,
                             nullable=False)
    time_aggregation = db.Column(db.String(2), primary_key=True, nullable=False, comment=' Time Aggregation ID')
    detection_group = db.Column(db.String(256), primary_key=True, nullable=False,
                                comment=' Detection Group Instance Name')
    date_time_utc = db.Column(db.DateTime(), primary_key=True, nullable=False, comment='Date/Time UTC')
    detection_period_group = db.Column(db.String(6),
                                       comment='Group represents the number of seconds since midnight of the date_time_utc')
    date_time = db.Column(db.DateTime(), nullable=False, comment='Place holder for Local Date/Time but may be UTC')
    detection_name = db.Column(db.String(256), nullable=False, comment='Name of the detection definition')
    expected_observation_count = db.Column(db.Integer(), nullable=False,
                                           comment='Represents the average of the daily values for history window days in baseline days that reflect the number of records used to generate the expected value for this detection_group/detection_period_group')
    expected_value = db.Column(oracle.NUMBER(),
                               comment='An approximate populated in the baseline process to indicate about what the value is expected to be')
    lower_baseline = db.Column(oracle.NUMBER(),
                               comment='Lower boundary generated by the baseline process will be used by realtime module as part of the calculation for the final_anomaly value')
    upper_baseline = db.Column(oracle.NUMBER(),
                               comment='Upper boundary generated by the baseline process will be used by realtime module as part of the calculation for the final_anomaly value')
    period_group_count = db.Column(oracle.NUMBER(), nullable=False,
                                   comment='Describes the daily periodicity of the underlying source Table expected values should reflect then number of time_aggregation intervals per day')
    days_in_baseline = db.Column(db.BigInteger(), nullable=False, comment='Number of days in the baseline process')
    meta_data = db.Column(db.String(4000), comment='Meta data associated with the detection')
    baseline_transition_date = db.Column(db.DateTime(), nullable=False,
                                         comment='Value used as the last timestamp in the baseline window when retrieving the metric value, should be one time_aggregation interval less than the first date_time_utc for the baseline run')
    # uscc_ci_name = db.Column(db.String(256), nullable=False, comment='Name of the USCC CI instance')
    rec_create_date = db.Column(db.DateTime(), nullable=False, comment='Record Create Date')
    last_update_date = db.Column(db.DateTime(), nullable=False, comment='Date of last update')

    def __init__(self, detection_id, time_aggregation, detection_group, date_time_utc, detection_period_group,
                 date_time, detection_name, expected_observation_count, expected_value, lower_baseline, upper_baseline,
                 period_group_count, days_in_baseline, meta_data, baseline_transition_date, uscc_ci_name,
                 rec_create_date=datetime.utcnow(), last_update_date=datetime.utcnow()):
        self.detection_id = detection_id
        self.time_aggregation = time_aggregation
        self.detection_group = detection_group
        self.date_time_utc = date_time_utc
        self.detection_period_group = detection_period_group
        self.date_time = date_time
        self.detection_name = detection_name
        self.expected_observation_count = expected_observation_count
        self.expected_value = expected_value
        self.lower_baseline = lower_baseline
        self.upper_baseline = upper_baseline
        self.period_group_count = period_group_count
        self.days_in_baseline = days_in_baseline
        self.meta_data = meta_data
        self.baseline_transition_date = baseline_transition_date
        self.uscc_ci_name = uscc_ci_name
        self.rec_create_date = rec_create_date
        self.last_update_date = last_update_date


class AdpDetectedResults(db.Model):
    __table_args__ = {"schema": "adp_beta"}
    time_aggregation = db.Column(db.String(2))
    detection_id = db.Column(db.BigInteger(), db.ForeignKey(AdpDetectionDefinitions.detection_id), primary_key=True)
    detection_group = db.Column(db.String(550), primary_key=True)
    date_time_utc = db.Column(db.DateTime(), primary_key=True)
    detection_period_group = db.Column(db.String(100))
    date_time = db.Column(db.TIMESTAMP())
    observation_count = db.Column(db.Numeric())
    expected_observation_count = db.Column(db.Numeric())
    metric_value = db.Column(db.Numeric())  # if oracle change to oracle.NUMBER()
    expected_value = db.Column(db.Numeric())  # if oracle change to oracle.NUMBER()
    lower_threshold = db.Column(db.Numeric())  # if oracle change to oracle.NUMBER()
    upper_threshold = db.Column(db.Numeric())  # if oracle change to oracle.NUMBER()
    period_group_count = db.Column(db.Numeric())
    days_in_baseline = db.Column(db.Numeric())
    final_anomaly = db.Column(db.Numeric())
    meta_data = db.Column(db.String(9192))
    published_flag = db.Column(db.Numeric())
    realtime_transition_date = db.Column(db.TIMESTAMP())
    rec_create_date = db.Column(db.DateTime())
    detection_name = db.Column(db.String(255))
    # uscc_ci_name = db.Column(db.String(255))

    def __init__(self, detection_id, detection_group, date_time_utc, detection_period_group, date_time,
                 observation_count,
                 expected_observation_count, metric_value, expected_value, lower_threshold, upper_threshold,
                 period_group_count,
                 days_in_baseline, final_anomaly, meta_data, published_flag, realtime_transition_date,
                 rec_create_date=datetime.utcnow(), uscc_ci_name=None, time_aggregation=None):
        self.detection_id = detection_id
        self.detection_group = detection_group
        self.date_time_utc = date_time_utc
        self.detection_period_group = detection_period_group
        self.date_time = date_time
        self.observation_count = observation_count
        self.expected_observation_count = expected_observation_count
        self.metric_value = metric_value
        self.expected_value = expected_value
        self.lower_threshold = lower_threshold
        self.upper_threshold = upper_threshold
        self.period_group_count = period_group_count
        self.days_in_baseline = days_in_baseline
        self.final_anomaly = final_anomaly
        self.meta_data = meta_data
        self.published_flag = published_flag
        self.realtime_transition_date = realtime_transition_date
        self.rec_create_date = rec_create_date
        self.uscc_ci_name = uscc_ci_name
        self.time_aggregation = time_aggregation
