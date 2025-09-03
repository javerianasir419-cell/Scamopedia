# api/models.py
"""
The API app doesn’t own database tables.
To avoid duplicating models (and migrations) that already live in the
`scams` app, we re-export those models here. This keeps imports like
`from api.models import Scam` working without creating conflicting tables.
"""

from scams.models import (
    Scam,
    ScamCategory,
    ScamCategoryAssociation,
    Comment,
    Like,
)

__all__ = [
    "Scam",
    "ScamCategory",
    "ScamCategoryAssociation",
    "Comment",
    "Like",
]