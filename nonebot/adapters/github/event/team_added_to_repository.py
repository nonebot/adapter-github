from githubkit_schemas.latest.models import WebhookTeamAddedToRepository

from ._base import Event


class TeamAddedToRepository(Event):
    payload: WebhookTeamAddedToRepository
