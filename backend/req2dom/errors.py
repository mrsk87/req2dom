"""Errors with messages that can be shown to the user."""


class Req2DomError(Exception):
    status_code = 500


class ExtractionError(Req2DomError):
    """The text was processed but no valid model came out of it."""

    status_code = 422


class ServiceUnavailableError(Req2DomError):
    """Something the method depends on is missing: a language model, a server or an API key."""

    status_code = 503
