from githubkit_schemas.latest.models import WebhookWorkflowRunInProgress

from ._base import Event


class WorkflowRunInProgress(Event):
    payload: WebhookWorkflowRunInProgress
