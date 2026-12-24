from githubkit_schemas.latest.models import WebhookDependabotAlertReintroduced

from ._base import Event


class DependabotAlertReintroduced(Event):
    payload: WebhookDependabotAlertReintroduced
