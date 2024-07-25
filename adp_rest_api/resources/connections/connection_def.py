from flask_restful import Resource
from flask import current_app as adp_api, Response

from adp_rest_api.resources.connections.schemas.connection_definitions import ConnectionDefinitionSchema


class ConnDef(Resource):
    """
    Resource class for CRUD operations against a single connection definition via the conn_id field/column
    """

    def __init__(self):
        pass

    def get(self) -> Response:
        """
        Return the information about a specifically identified connection_definition ID.

        :return: namedtuple with fields expected by the `decorators`: @conditional_marshal
        """
        schema = ConnectionDefinitionSchema()
        request_params_results = ApiUtils.request_schemas_load([ConnectionDefinitionRequestQueryParamsSchema()])
        resp_tuple = namedtuple("ConnectionDefinitions", field_names=["data", "request_params", "envelope_name"])
        """Set all body parameters as instance attributes of this class."""
        for k, v in request_params_results.get("query").items():
            setattr(self, k, v)
        conn_def = ConnectionDefinition.query.get(self.conn_id)
        if conn_def is not None:
            return resp_tuple(data=[conn_def], request_params=request_params_results.get("query"),
                              envelope_name="connection_definitions")
        else:
            raise EntryNotFoundError


    def post(self) -> Response:
        """

        :return:
        """
        self.conn_defs_parser.add_argument('connection_name', type=str, required=True, location="form")
        self.conn_defs_parser.add_argument('conn_type_id', type=int, required=True, location="form")
        self.conn_defs_parser.add_argument('conn_status', default='Defined', type=str, required=True, location="form")
        self.conn_defs_parser.add_argument('owner_email_addr', type=str, required=True, location="form")
        self.conn_defs_parser.add_argument('runerr_alert_email_addr', type=str, location="form")
        self.conn_defs_parser.add_argument('update_by_email_addr', type=str, location="form")


        self.conn_defs_parser.add_argument('host', type=str, location="form")# INFO: use for existence query
        self.conn_defs_parser.add_argument('port', type=str, location="form")
        self.conn_defs_parser.add_argument('service', type=str, location="form")
        self.conn_defs_parser.add_argument('schema', type=str, location="form")
        self.conn_defs_parser.add_argument('fqdn', type=str, location="form")
        self.conn_defs_parser.add_argument('realm', type=str, location="form")
        self.conn_defs_parser.add_argument('principal', type=str, location="form")
        self.conn_defs_parser.add_argument('keytab_env', type=str, location="form")
        self.conn_defs_parser.add_argument('keytab_path_env', type=str, location="form")
        self.conn_defs_parser.add_argument('user_env', type=str, location="form")
        self.conn_defs_parser.add_argument('pass_env', type=str, location="form")
        self.conn_defs_parser.add_argument('topiclist', type=str, location="form")
        self.conn_defs_parser.add_argument('supported_by_email_addr', type=str, location="form")
        self.conn_defs_parser.add_argument('connection_parameters_json', type=str, location="form")
        self.conn_defs_parser.add_argument('connection_notes', type=str, location="form")
        self.conn_defs_parser.add_argument('conn_settings_json', type=str, location="form")


        get_args = self.conn_defs_parser.parse_args()
        try:
            existing_conn_def = ConnectionDefinition.query.filter_by(host=get_args.get("host"),
                                                                     port=get_args.get("port"),
                                                                     service=get_args.get("service"),
                                                                     schema=get_args.get("schema"),
                                                                     realm=get_args.get("realm"),
                                                                     fqdn=get_args.get("fqdn"),
                                                                     principal=get_args.get("principal"),
                                                                     topiclist=get_args.get("topiclist")).one_or_none()
        except MultipleResultsFound:
            kpi_api.logger.exception(f"Data Integrity error, multiple entries already exist for connection definition with "
                                     f"host: {get_args.get('host')} and "
                                     f"port: {get_args.get('port')} and "
                                     f"service: {get_args.get('service')}")
            raise MultipleEntriesExist


        if existing_conn_def is None:
            new_conn_def = ConnectionDefinition(connection_name=get_args.get("connection_name"),
                                                conn_type_id=get_args.get("conn_type_id"),
                                                conn_status=get_args.get("conn_status"),
                                                owner_email_addr=get_args.get("owner_email_addr") if get_args.get(
                                                    "owner_email_addr") is None else get_args.get(
                                                    "owner_email_addr").replace(
                                                    " ", ""),
                                                runerr_alert_email_addr=get_args.get("runerr_alert_email_addr") if get_args.get(
                                                    "owner_email_addr") is None else get_args.get(
                                                    "owner_email_addr").replace(
                                                    " ", ""),
                                                rec_create_date=datetime.utcnow(),
                                                update_by_email_addr=get_args.get("update_by_email_addr") if get_args.get(
                                                    "owner_email_addr") is None else get_args.get(
                                                    "owner_email_addr").replace(
                                                    " ", ""),
                                                host=get_args.get('host'),
                                                port=get_args.get('port'),
                                                service=get_args.get('service'),
                                                schema=get_args.get('schema'),
                                                realm=get_args.get('realm'),
                                                fqdn=get_args.get('fqdn'),
                                                principal=get_args.get('principal'),
                                                keytab_env=get_args.get('keytab_env'),
                                                keytab_path_env=get_args.get('keytab_path_env'),
                                                user_env=get_args.get('user_env'),
                                                pass_env=get_args.get('pass_env'),
                                                topiclist=get_args.get('topiclist'),
                                                supported_by_email_addr=get_args.get('supported_by_email_addr'),
                                                connection_parmeters_json=get_args.get('connection_parameters_json'),
                                                connection_notes=get_args.get('connection_notes'),
                                                conn_settings_json=get_args.get('conn_settings_json')
                                                )
            db.session.add(new_conn_def)
            db.session.commit()
            return jsonify(success=f"Entry with name {new_conn_def.connection_name} has been created with id: "
                                   f"{new_conn_def.conn_id}")
        else:
            raise AlreadyExistsError


    def put(self) -> Response:
        """
        Update a Connection Definition database entry.

        :return: Flask Response object
        """
        self.conn_defs_parser.add_argument('conn_id', type=int, required=True, location="form")
        self.conn_defs_parser.add_argument('connection_name', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('conn_type_id', type=int, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('conn_status', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('owner_email_addr', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('runerr_alert_email_addr', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('update_by_email_addr', type=str, location="form",store_missing=False)


        self.conn_defs_parser.add_argument('host', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('port', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('service', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('schema', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('fqdn', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('realm', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('principal', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('keytab_env', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('keytab_path_env', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('user_env', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('pass_env', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('topiclist', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('supported_by_email_addr', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('connection_parameters_json', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('connection_notes', type=str, location="form",store_missing=False)
        self.conn_defs_parser.add_argument('conn_settings_json', type=str, location="form",store_missing=False)


        get_args = self.conn_defs_parser.parse_args()
        found_conn_def = ConnectionDefinition.query.get(get_args.get("conn_id"))
        if found_conn_def is not None:
            try:
                found_conn_def = Common.set_class_obj_attrs(cls_obj=found_conn_def, attr_value_dict=get_args)
                db.session.commit()
                return jsonify(success=True)
            except AttributeError:
                kpi_api.logger.exception(f"Error updating Connection Definition | {found_conn_def.conn_id}.")
                raise InternalServerError
        else:
            raise EntryNotFoundError


    def delete(self) -> Response:
        """
        For a given connection id (primary key) delete the entry from the database.
        :return: Flask Response object
        """
        self.conn_defs_parser.add_argument("conn_id", type=int, required=True, location="args")
        get_args = self.conn_defs_parser.parse_args()
        conn_id = ConnectionDefinition.query.get(get_args.get("conn_id"))
        if conn_id is not None:
            db.session.delete(conn_id)
            db.session.commit()
            return jsonify(success=f"Entry with name {conn_id.connection_name} has been deleted with id: "
                                   f"{conn_id.conn_id}")
        else:
            raise EntryNotFoundError