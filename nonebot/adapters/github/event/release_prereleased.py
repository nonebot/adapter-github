from githubkit_schemas.latest.models import WebhookReleasePrereleased

from ._base import Event


class ReleasePrereleased(Event):
    payload: WebhookReleasePrereleased
