from githubkit_schemas.latest.models import WebhookRepositoryUnarchived

from ._base import Event


class RepositoryUnarchived(Event):
    payload: WebhookRepositoryUnarchived
