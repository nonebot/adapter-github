from githubkit_schemas.latest.models import WebhookPersonalAccessTokenRequestApproved

from ._base import Event


class PersonalAccessTokenRequestApproved(Event):
    payload: WebhookPersonalAccessTokenRequestApproved
