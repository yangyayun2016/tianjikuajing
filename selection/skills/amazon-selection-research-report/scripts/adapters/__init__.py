"""Official-export and MCP adapters.

Adapters never invent numbers. If a connector or file is absent, they return a
structured gap. They do not scrape unofficial or internal APIs.
"""

from .base import AdapterResult, BaseAdapter, merge_fragments
from .sif import SifAdapter
from .sellersprite import SellerSpriteAdapter
from .sorftime import SorftimeAdapter
from .google_trends import GoogleTrendsAdapter
from .patsnap import PatSnapAdapter

ADAPTERS = {
    "user-sif": SifAdapter,
    "sellersprite": SellerSpriteAdapter,
    "sorftime": SorftimeAdapter,
    "google_trends": GoogleTrendsAdapter,
    "patsnap": PatSnapAdapter,
}

__all__ = [
    "ADAPTERS",
    "AdapterResult",
    "BaseAdapter",
    "GoogleTrendsAdapter",
    "PatSnapAdapter",
    "SellerSpriteAdapter",
    "SifAdapter",
    "SorftimeAdapter",
    "merge_fragments",
]
