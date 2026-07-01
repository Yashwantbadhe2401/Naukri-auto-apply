class NaukriAutomationException(Exception):
    """Base exception for the project."""
    pass


class LoginFailedException(NaukriAutomationException):
    """Raised when login fails."""
    pass


class SessionExpiredException(NaukriAutomationException):
    """Raised when session is expired."""
    pass


class JobSearchException(NaukriAutomationException):
    """Raised when job search fails."""
    pass


class ApplyJobException(NaukriAutomationException):
    """Raised when applying to a job fails."""
    pass