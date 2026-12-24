from githubkit_schemas.latest.models import WebhookProjectClosed

from ._base import Event


class ProjectClosed(Event):
    payload: WebhookProjectClosed
