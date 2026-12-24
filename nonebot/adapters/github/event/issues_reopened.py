from githubkit_schemas.latest.models import WebhookIssuesReopened

from ._base import Event


class IssuesReopened(Event):
    payload: WebhookIssuesReopened
