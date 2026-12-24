from githubkit_schemas.latest.models import WebhookGithubAppAuthorizationRevoked

from ._base import Event


class GithubAppAuthorizationRevoked(Event):
    payload: WebhookGithubAppAuthorizationRevoked
