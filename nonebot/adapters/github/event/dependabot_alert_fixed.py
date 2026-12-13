from githubkit_schemas.latest.models import WebhookDependabotAlertFixed

from ._base import Event


class DependabotAlertFixed(Event):
    payload: WebhookDependabotAlertFixed
