from githubkit_schemas.latest.models import WebhookMergeGroupDestroyed

from ._base import Event


class MergeGroupDestroyed(Event):
    payload: WebhookMergeGroupDestroyed
