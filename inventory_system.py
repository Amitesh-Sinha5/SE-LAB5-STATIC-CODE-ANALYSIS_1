"""Inventory System Module.

Provides basic functions to manage an in-memory inventory safely.
Implements add, remove, load, save, and reporting utilities.
"""

from __future__ import annotations
import json
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

# Example in-memory inventory structure:
# stock_data = {"apple": {"qty": 10, "min_qty": 3}, ...}
stock_data: Dict[str, Dict[str, Any]] = {}


def add_item(name: str, qty: int, min_qty: int = 1) -> None:
    """Add qty of an item to the global inventory (creates item if missing)."""
    if qty < 0:
        raise ValueError("qty must be non-negative")
    item = stock_data.get(name)
    if item is None:
        stock_data[name] = {"qty": qty, "min_qty": min_qty}
        logger.info("Created item %s with qty=%d", name, qty)
    else:
        item["qty"] += qty
        logger.info(
            "Increased %s by %d. New qty=%d",
            name,
            qty,
            item["qty"],
        )


def remove_item(name: str, qty: int) -> None:
    """Remove qty of an item from inventory. Raises KeyError/ValueError."""
    if qty < 0:
        raise ValueError("qty must be non-negative")
    if name not in stock_data:
        raise KeyError(f"Item '{name}' not found in inventory")
    if stock_data[name]["qty"] < qty:
        raise ValueError("Not enough quantity to remove")
    stock_data[name]["qty"] -= qty
    logger.info(
        "Removed %d of %s. Remaining qty=%d",
        qty,
        name,
        stock_data[name]["qty"],
    )
    if stock_data[name]["qty"] == 0:
        # remove item when quantity becomes zero
        del stock_data[name]
        logger.info(
            "Item %s removed from inventory (qty reached 0)",
            name,
        )


def get_qty(name: str) -> int:
    """Return quantity for an item. Raises KeyError if item missing."""
    if name not in stock_data:
        raise KeyError(f"Item '{name}' not found")
    return int(stock_data[name]["qty"])


def load_data(filename: str) -> None:
    """Load inventory from JSON file into global stock_data."""
    try:
        with open(filename, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, dict):
            raise ValueError("Loaded data must be a dict")
        # validate minimal structure
        for _, v in data.items():
            if not isinstance(v, dict) or "qty" not in v:
                raise ValueError("Each item must be a dict with a 'qty' key")
        stock_data.clear()
        stock_data.update(data)
        logger.info("Loaded inventory from %s", filename)
    except FileNotFoundError:
        logger.warning(
            "File %s not found. Starting with empty inventory.",
            filename,
        )
    except json.JSONDecodeError as exc:
        logger.error("Failed to parse JSON from %s: %s", filename, exc)
        raise


def save_data(filename: str) -> None:
    """Save current stock_data to a JSON file using explicit encoding."""
    with open(filename, "w", encoding="utf-8") as fh:
        json.dump(stock_data, fh, indent=2)
    logger.info(
        "Saved inventory to %s",
        filename,
    )


def print_data() -> None:
    """Pretty print current inventory to stdout."""
    if not stock_data:
        print("Inventory is empty.")
        return
    for item, info in stock_data.items():
        print(
            f"{item}: qty={info.get('qty', 0)}, "
            f"min_qty={info.get('min_qty', 'N/A')}"
        )


def check_low_items() -> Dict[str, int]:
    """Return a dict of items that are below their minimum quantity."""
    low = {}
    for item, info in stock_data.items():
        qty = int(info.get("qty", 0))
        min_q = int(info.get("min_qty", 0))
        if qty < min_q:
            low[item] = qty
    return low


def _demo() -> None:
    """Small demo function used when module executed directly."""
    # Populate some demo data and demonstrate functionality.
    add_item("apple", 10, min_qty=3)
    add_item("banana", 2, min_qty=5)
    print_data()
    low = check_low_items()
    if low:
        print("Low items:", low)


if __name__ == "__main__":
    _demo()
