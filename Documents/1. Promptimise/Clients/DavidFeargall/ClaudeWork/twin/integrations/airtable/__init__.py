"""Airtable MDM connector — primary data source."""

from .client import AirtableClient
from .cache import AirtableCache
from .tables import Table

__all__ = ["AirtableClient", "AirtableCache", "Table"]
