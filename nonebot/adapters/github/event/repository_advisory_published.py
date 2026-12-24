from githubkit_schemas.latest.models import WebhookRepositoryAdvisoryPublished

from ._base import Event


class RepositoryAdvisoryPublished(Event):
    payload: WebhookRepositoryAdvisoryPublished
