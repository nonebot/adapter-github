from githubkit_schemas.latest.models import WebhookProjectCardCreated

from ._base import Event


class ProjectCardCreated(Event):
    payload: WebhookProjectCardCreated
