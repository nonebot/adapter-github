from githubkit_schemas.latest.models import WebhookDependabotAlertReopened

from ._base import Event


class DependabotAlertReopened(Event):
    payload: WebhookDependabotAlertReopened
