

from __future__ import annotations

from dataclasses import dataclass

from arccos_core import calculate_arccos
from exceptions import ArccosError


@dataclass(frozen=True)
class CalculationResult:
   

    success: bool
    display_text: str
    status_text: str


class ArccosController: 
   

    def submit(self, raw_input: str) -> CalculationResult:
        
        text = raw_input.strip()

        if not text:
            return CalculationResult(
                success=False,
                display_text="",
                status_text=(
                    "Please enter a number between -1 and 1."
                ),
            )

        try:
            x = float(text)
        except ValueError:
            return CalculationResult(
                success=False,
                display_text="",
                status_text=(
                    f'"{text}" is not a valid number. Please enter a '
                    f"numeric value, e.g. 0.5 or -1."
                ),
            )

        try:
            result = calculate_arccos(x)
        except ArccosError as error:
            return CalculationResult(
                success=False,
                display_text="",
                status_text=str(error),
            )

        return CalculationResult(
            success=True,
            display_text=f"{result:.6f} radians",
            status_text=f"Calculated arccos({x}) successfully.",
        )
