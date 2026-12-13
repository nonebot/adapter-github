from githubkit_schemas.latest.models import WebhookProjectCardMoved

from ._base import Event


class ProjectCardMoved(Event):
    payload: WebhookProjectCardMoved
