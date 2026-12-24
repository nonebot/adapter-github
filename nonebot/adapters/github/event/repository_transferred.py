from githubkit_schemas.latest.models import WebhookRepositoryTransferred

from ._base import Event


class RepositoryTransferred(Event):
    payload: WebhookRepositoryTransferred
