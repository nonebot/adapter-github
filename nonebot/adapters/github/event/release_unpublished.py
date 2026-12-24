from githubkit_schemas.latest.models import WebhookReleaseUnpublished

from ._base import Event


class ReleaseUnpublished(Event):
    payload: WebhookReleaseUnpublished
