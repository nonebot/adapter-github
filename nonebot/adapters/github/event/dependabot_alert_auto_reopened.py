from githubkit_schemas.latest.models import WebhookDependabotAlertAutoReopened

from ._base import Event


class DependabotAlertAutoReopened(Event):
    payload: WebhookDependabotAlertAutoReopened
