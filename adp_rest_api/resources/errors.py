from typing import Any, Union


from flask import jsonify, Response
from werkzeug.exceptions import HTTPException


class AlreadyExistsError(HTTPException):
    pass


class EntryNotFoundError(HTTPException):
    pass


class MultipleEntriesExist(HTTPException):
    pass


class InternalServerError(HTTPException):
    pass


errors = {
    "InternalServerError": {
        "message": "An internal error has occurred.",
        "status": 500
    },
    "AlreadyExistsError": {
        "message": "Entry already exists.",
        "status": 409,
    },
    "EntryNotFoundError": {
        "message": "Entry not found for provided ID.",
        "status": 204
    },
    "MultipleEntriesExist": {
        "message": "Multiple entries already exist for given create entry info.",
        "status": 500
    }
}


def already_exists_error(extra_data: Any) -> Response:
    """

    :param extra_data:
    :return:
    """
    response = jsonify({
        "status": 409,
        "message": "Entry already exists",
        "extra_info": extra_data
    })
    response.status_code = 409
    return response


def entry_not_found_error(extra_data: Any) -> Response:
    """

    :param extra_data:
    :return:
    """
    response = jsonify({
        "status": 500,
        "message": "Entry not found",
        "extra_info": extra_data
    })
    response.status_code = 500
    return response


def parameter_validation_error(message: Union[str, dict], extra_data: Any = "") -> Response:
    """

    :param message:
    :param extra_data:
    :return:
    """
    response = jsonify({
        "status": 400,
        "message": message,
        "extra_info": extra_data
    })
    response.status_code = 400
    return response


def too_many_definitions_match(message: Union[str, dict], extra_data: Any = "") -> Response:
    """

    :param message:
    :param extra_data:
    :return:
    """
    response = jsonify({
        "status": 460,
        "message": message,
        "extra_info": extra_data
    })
    response.status_code = 460
    return response


def duplicate_definition(message: Union[str, dict], extra_data: Any = "") -> Response:
    """

    :param message:
    :param extra_data:
    :return:
    """
    response = jsonify({
        "status": 461,
        "message": message,
        "extra_info": extra_data
    })
    response.status_code = 461
    return response