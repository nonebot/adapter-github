from githubkit_schemas.latest.models import WebhookReleaseDeleted

from ._base import Event


class ReleaseDeleted(Event):
    payload: WebhookReleaseDeleted
