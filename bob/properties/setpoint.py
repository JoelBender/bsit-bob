"""``Setpoint`` lives in ``bob.core``; it is imported here so that
``bob.properties.Setpoint`` and ``bob.properties.setpoint.Setpoint`` keep
working.
"""

from ..core import Setpoint

__all__ = ["Setpoint"]
