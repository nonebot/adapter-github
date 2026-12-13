from githubkit_schemas.latest.models import WebhookRepositoryRulesetCreated

from ._base import Event


class RepositoryRulesetCreated(Event):
    payload: WebhookRepositoryRulesetCreated
