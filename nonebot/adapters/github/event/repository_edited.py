from githubkit_schemas.latest.models import WebhookRepositoryEdited

from ._base import Event


class RepositoryEdited(Event):
    payload: WebhookRepositoryEdited
