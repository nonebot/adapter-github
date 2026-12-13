from githubkit_schemas.latest.models import WebhookWorkflowJobQueued

from ._base import Event


class WorkflowJobQueued(Event):
    payload: WebhookWorkflowJobQueued
