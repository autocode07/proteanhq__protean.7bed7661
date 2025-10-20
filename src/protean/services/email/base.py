""" Define base classes for use by implementations """


class BaseEmailBackend:
    """
    Base class for email backend implementations.
    Subclasses must at least overwrite send_messages().
    open() and close() can be called indirectly by using a backend object as a
    context manager:
       with backend as connection:
           # do something with connection
           pass
    """

    def __init__(self, fail_silently=False, **kwargs):
        """TODO: Implement this function"""
        pass

    def open(self):
        """
        Open a network connection.
        This method can be overwritten by backend implementations to
        open a network connection.
        It's up to the backend implementation to track the status of
        a network connection if it's needed by the backend.
        This method can be called by applications to force a single
        network connection to be used when sending mails. See the
        send_messages() method of the SMTP backend for a reference
        implementation.
        The default implementation does nothing.
        """
        """TODO: Implement this function"""
        pass

    def close(self):
        """Close a network connection."""
        """TODO: Implement this function"""
        pass

    def __enter__(self):
        """TODO: Implement this function"""
        pass

    def __exit__(self, exc_type, exc_value, traceback):
        """TODO: Implement this function"""
        pass

    def send_messages(self, email_messages):
        """
        Send one or more EmailMessage objects and return the number of email
        messages sent.
        """
        """TODO: Implement this function"""
        pass
