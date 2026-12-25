"""Exceptions for the Vacuula core SDK and integration."""

from __future__ import annotations

from typing import Any

try:
    from homeassistant.exceptions import HomeAssistantError as _BaseError
except ImportError:  # pragma: no cover
    _BaseError = Exception  # type: ignore[assignment,misc]


class VacuulaApiError(_BaseError):
    """Exception raised for Vacuula API errors."""


class VacuulaCommandRejectedError(VacuulaApiError):
    """Exception raised when a robot rejects a command (e.g. hardware/nav error)."""

    def __init__(
        self,
        message: str,
        *,
        error_code: str | None = None,
        alert: str | None = None,
        state: int | None = None,
        response: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.error_code = error_code
        self.alert = alert
        self.state = state
        self.response = response


class VacuulaAuthError(VacuulaApiError):
    """Exception raised when authentication with Vacuula server fails."""


class VacuulaConnectionError(VacuulaApiError):
    """Exception raised when HTTP or socket transport fails."""
