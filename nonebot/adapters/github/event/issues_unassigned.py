from githubkit_schemas.latest.models import WebhookIssuesUnassigned

from ._base import Event


class IssuesUnassigned(Event):
    payload: WebhookIssuesUnassigned
