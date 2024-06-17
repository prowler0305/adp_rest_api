# Adp_rest_api
Supports Python >= 3.6

---

A Flask Restful based framework application that allows for CRUD operations for Anomaly Detection data.

## Configuration
The app uses Flasks `config.from_object()` mechanism that allows a class object to be passed. This is contained in the `config.py` module and is structured
using an inheritance class structure. There is a `BasicConfig` class that contains configuration attributes regardless of the environment and is the foundation
for the environment specific subclasses.

Because the way the Flask framework package is designed these environment specific subclasses and base config class can be used to:
* to configure Flask itself and its extensions.
* pass in application specific configuration data.

This allows the application to have a centralized configuration object allow for high maintainability.

## Running the App
The design of the app is setup to allow seamless execution across different platforms. This allows the app to run locally for development and unit testing purposes
as well built as a container image and deployed.

### Package Installation
It is recommended to install the packages needed for this application into an isolated Python environment (either using `virtualenv` or `conda`).

To install the dependent packages use the following pip command:

```python
pip install -r requirements.txt
```

### Environment Variables
These are the variables that need to be defined when executing:

| Variable Name | Description                                                          | Possible values/Examples                                                                                                 |
| ------------- |----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| `app_env`     | Indicates which class to use when configuring the Flask app instance | `config.DevelopmentConfig`<br>`config.QaConfig`<br>`config.UatConfig`<br>`config.StgConfig`<br>`config.ProductionConfig` |
| `db_user`     | POSTGRES server username                                                                                                  |
| `db_pass`     | Password for POSTGRES username                                                                                                         |
| `db_url`      | POSTGRES Host name                                                                                                        | e.g. `ilscha03-devedb-01.uscc.com`                                           
| `db_port`     | POSTGRES Port number                                                                                                      | e.g. `5480`                                                                  
| `db_name`     | POSTGRES database name                                                                                                    | `eoc_tracker`                                                                
| `DEBUG`       | Turn on or off Flask Debugger                                        | `True` or `False`                                                                                                        |

