from githubkit_schemas.latest.models import WebhookCodeScanningAlertFixed

from ._base import Event


class CodeScanningAlertFixed(Event):
    payload: WebhookCodeScanningAlertFixed
