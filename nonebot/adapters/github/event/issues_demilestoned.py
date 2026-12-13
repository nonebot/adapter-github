from githubkit_schemas.latest.models import WebhookIssuesDemilestoned

from ._base import Event


class IssuesDemilestoned(Event):
    payload: WebhookIssuesDemilestoned
