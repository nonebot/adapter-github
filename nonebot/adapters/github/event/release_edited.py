from githubkit_schemas.latest.models import WebhookReleaseEdited

from ._base import Event


class ReleaseEdited(Event):
    payload: WebhookReleaseEdited
