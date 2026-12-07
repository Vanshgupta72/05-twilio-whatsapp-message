import json
import math
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path


_CENT = Decimal("0.01")


class ExpenseTracker:
    def __init__(self, storage_path=None):
        project_dir = Path(__file__).resolve().parent
        self.storage_path = Path(storage_path) if storage_path else project_dir / "data" / "expenses.json"
        self.expenses = self.load_expenses()

    @staticmethod
    def _validated_amount(amount):
        if isinstance(amount, bool):
            raise ValueError("Amount must be a finite number greater than zero.")
        try:
            value = Decimal(str(amount))
            if not value.is_finite() or value <= 0:
                raise ValueError("Amount must be a finite number greater than zero.")
            rounded = value.quantize(_CENT, rounding=ROUND_HALF_UP)
        except (InvalidOperation, TypeError, ValueError) as exc:
            if isinstance(exc, ValueError) and str(exc).startswith("Amount must"):
                raise
            raise ValueError("Amount must be a valid finite number.") from exc
        if rounded <= 0:
            raise ValueError("Amount must be at least 0.01.")
        return float(rounded)

    @staticmethod
    def _validated_text(value, field):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} cannot be empty.")
        return value.strip()

    def load_expenses(self):
        if not self.storage_path.exists():
            return []
        try:
            data = json.loads(self.storage_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as exc:
            raise ValueError(f"Expense data could not be read: {exc}") from exc
        if not isinstance(data, list):
            raise ValueError("Expense data must be a JSON list.")

        migrated = []
        for index, item in enumerate(data, start=1):
            if isinstance(item, list) and len(item) == 3:
                name, amount, category = item
                record = {"id": index, "name": name, "amount": amount, "category": category}
            elif isinstance(item, dict):
                record = item
            else:
                raise ValueError(f"Invalid expense record at position {index}.")
            try:
                raw_id = record.get("id", index)
                if isinstance(raw_id, bool) or int(raw_id) != raw_id:
                    raise ValueError
                expense_id = int(raw_id)
                if expense_id <= 0:
                    raise ValueError
                cleaned = {
                    "id": expense_id,
                    "name": self._validated_text(record["name"], "Expense name"),
                    "amount": self._validated_amount(record["amount"]),
                    "category": self._validated_text(record["category"], "Category"),
                }
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(f"Invalid expense record at position {index}: {exc}") from exc
            migrated.append(cleaned)
        ids = [item["id"] for item in migrated]
        if len(ids) != len(set(ids)):
            raise ValueError("Expense IDs must be unique.")
        return migrated

    def save_expenses(self):
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        temp_path = self.storage_path.with_suffix(self.storage_path.suffix + ".tmp")
        try:
            temp_path.write_text(
                json.dumps(self.expenses, indent=4, ensure_ascii=False, allow_nan=False),
                encoding="utf-8"
            )
            temp_path.replace(self.storage_path)
        finally:
            if temp_path.exists():
                temp_path.unlink()

    def add_expense(self, name, amount, category):
        expense = {
            "id": max((item["id"] for item in self.expenses), default=0) + 1,
            "name": self._validated_text(name, "Expense name"),
            "amount": self._validated_amount(amount),
            "category": self._validated_text(category, "Category"),
        }
        self.expenses.append(expense)
        try:
            self.save_expenses()
        except OSError:
            self.expenses.pop()
            raise
        return dict(expense)

    def list_expenses(self):
        return [dict(item) for item in self.expenses]

    def total_expenses(self):
        total = sum(
            (Decimal(str(item["amount"])) for item in self.expenses),
            Decimal("0"),
        )
        return float(total.quantize(_CENT, rounding=ROUND_HALF_UP))

    def category_summary(self):
        summary = {}
        for item in self.expenses:
            category = item["category"]
            summary[category] = (
                summary.get(category, Decimal("0"))
                + Decimal(str(item["amount"]))
            )
        return {
            key: float(value.quantize(_CENT, rounding=ROUND_HALF_UP))
            for key, value in summary.items()
        }

    def search_by_category(self, category):
        query = self._validated_text(category, "Category").casefold()
        return [dict(item) for item in self.expenses if item["category"].casefold() == query]

    def update_expense(self, expense_id, name, amount, category):
        if isinstance(expense_id, bool) or not isinstance(expense_id, int) or expense_id <= 0:
            raise ValueError("Expense ID must be a positive integer.")
        for index, item in enumerate(self.expenses):
            if item["id"] == expense_id:
                updated = {
                    "id": expense_id,
                    "name": self._validated_text(name, "Expense name"),
                    "amount": self._validated_amount(amount),
                    "category": self._validated_text(category, "Category"),
                }
                original = self.expenses[index]
                self.expenses[index] = updated
                try:
                    self.save_expenses()
                except OSError:
                    self.expenses[index] = original
                    raise
                return True
        return False

    def delete_expense(self, expense_id):
        if isinstance(expense_id, bool) or not isinstance(expense_id, int) or expense_id <= 0:
            raise ValueError("Expense ID must be a positive integer.")
        for index, item in enumerate(self.expenses):
            if item["id"] == expense_id:
                removed = self.expenses.pop(index)
                try:
                    self.save_expenses()
                except OSError:
                    self.expenses.insert(index, removed)
                    raise
                return dict(removed)
        return None
