from githubkit_schemas.latest.models import WebhookTeamDeleted

from ._base import Event


class TeamDeleted(Event):
    payload: WebhookTeamDeleted
