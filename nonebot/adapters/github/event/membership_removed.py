from githubkit_schemas.latest.models import WebhookMembershipRemoved

from ._base import Event


class MembershipRemoved(Event):
    payload: WebhookMembershipRemoved
