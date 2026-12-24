from githubkit_schemas.latest.models import WebhookDiscussionUnpinned

from ._base import Event


class DiscussionUnpinned(Event):
    payload: WebhookDiscussionUnpinned
