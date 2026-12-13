from githubkit_schemas.latest.models import WebhookSponsorshipTierChanged

from ._base import Event


class SponsorshipTierChanged(Event):
    payload: WebhookSponsorshipTierChanged
