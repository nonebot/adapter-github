from githubkit_schemas.latest.models import WebhookCustomPropertyDeleted

from ._base import Event


class CustomPropertyDeleted(Event):
    payload: WebhookCustomPropertyDeleted
