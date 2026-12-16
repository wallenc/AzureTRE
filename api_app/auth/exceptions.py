class AuthError(Exception):
    """Base class for all authentication and authorisation errors."""


class TokenExpired(AuthError):
    """The JWT has passed its expiry time."""


class TokenSignatureInvalid(AuthError):
    """The JWT signature does not match the signing key."""


class TokenInvalid(AuthError):
    """The JWT is structurally invalid or fails claims validation."""


class TokenVersionMismatch(AuthError):
    """The JWT is a v1.0 access token, but the API requires a v2.0 access token.

    This happens when an app registration's `api.requestedAccessTokenVersion`
    manifest property is unset (or 1) instead of 2, so Entra ID issues v1.0
    tokens that fail the v2.0 issuer/audience checks.
    """


class InsufficientPermissions(AuthError):
    """The authenticated user does not hold the required role."""


class WorkspaceNotFound(AuthError):
    """The requested workspace could not be found."""
