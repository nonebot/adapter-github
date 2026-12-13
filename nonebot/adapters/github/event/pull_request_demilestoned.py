from githubkit_schemas.latest.models import WebhookPullRequestDemilestoned

from ._base import Event


class PullRequestDemilestoned(Event):
    payload: WebhookPullRequestDemilestoned
