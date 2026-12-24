from githubkit_schemas.latest.models import WebhookInstallationRepositoriesAdded

from ._base import Event


class InstallationRepositoriesAdded(Event):
    payload: WebhookInstallationRepositoriesAdded
