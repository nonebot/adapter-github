from githubkit_schemas.latest.models import WebhookSecretScanningScanCompleted

from ._base import Event


class SecretScanningScanCompleted(Event):
    payload: WebhookSecretScanningScanCompleted
