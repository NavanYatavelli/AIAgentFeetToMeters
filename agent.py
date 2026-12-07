"""Small tool-using agent: parse intent, select tool, execute, explain."""
import re
from decimal import Decimal, InvalidOperation
from converter import feet_to_meters

class ConversionAgent:
    def run(self, request: str) -> str:
        text = request.strip().lower()
        if not re.search(r"\b(feet|foot|ft)\b", text):
            return "Please specify a value in feet, e.g. 'convert 12 feet to meters'."
        if re.search(r"\b(to|into)\s+(feet|foot|ft)\b", text):
            return "This agent supports feet to meters only."
        match = re.search(r"(?<![\w.])[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?![\w.])", text)
        if not match:
            return "Please provide a numeric value in feet."
        try:
            feet = Decimal(match.group())
            meters = feet_to_meters(feet)
        except InvalidOperation:
            return "Invalid numeric value."
        result = format(meters.normalize(), 'f')
        return f"{feet} feet = {result} meters (1 foot = 0.3048 meters)."
