import environ
import os
from pathlib import Path


from django.db.models import TextChoices


class EnvironmentType(TextChoices):
    PRODUCTION = "prodcution"
    TESTING = "testing"



env = environ.Env(
    # set casting, default value
    DEBUG=(bool, False),
    SECRET_KEY=(str, "dummy_secret"),
    ENVIRONMENT=( EnvironmentType, EnvironmentType.PRODUCTION ),
    WORKING_INSIDE_CONTAINER = (bool, False),

)

environ.Env.read_env(os.path.join(BASE_DIR, '.env'))
__all__ = ["env"]
