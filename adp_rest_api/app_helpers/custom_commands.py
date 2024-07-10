import secrets
from click import secho
from flask_script import Command, Option

CACHED_TOKEN = None


class AdminToken(Command):
    """My custom command!"""

    # CACHED_TOKEN = None

    def __init__(self, default_generate=False):
        self.default_generate = default_generate

    def get_options(self):
        return [
            Option("--generate", "-g", dest="generate", default=self.default_generate, choices=["True", "False"])
        ]

    def run(self, generate):
        global CACHED_TOKEN
        if generate:
            secret_key = secrets.token_hex()
            secho(f"Admin Token: {secret_key}")
            CACHED_TOKEN = secret_key
            # AdminToken.CACHED_TOKEN = secret_key
        else:
            # if AdminToken.CACHED_TOKEN is not None:
            if CACHED_TOKEN is not None:
                # secho(f"Current Admin Token: {AdminToken.CACHED_TOKEN}", fg="green")
                secho(f"Current Admin Token: {CACHED_TOKEN}", fg="green")
            else:
                secho("Token has not be generated yet. Please run command with -g/--generate=True option.", fg="red")
