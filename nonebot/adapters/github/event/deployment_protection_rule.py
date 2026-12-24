from githubkit_schemas.latest.models import WebhookDeploymentProtectionRuleRequested

from ._base import Event


class DeploymentProtectionRuleRequested(Event):
    payload: WebhookDeploymentProtectionRuleRequested
