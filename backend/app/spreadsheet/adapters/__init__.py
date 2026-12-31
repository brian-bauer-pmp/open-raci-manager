"""Reader adapter contracts. Adapters are stateless and return
ParsedSheet lists; all security guards live in the pipeline."""
from .base import SpreadsheetReader

__all__ = ["SpreadsheetReader"]
