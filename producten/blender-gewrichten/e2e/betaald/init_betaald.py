

# Alleen in de betaalde build: maak_zip.sh zet dit achter __init__.py (ontwerp betaald v1.1).
from . import betaald as _betaald  # noqa: E402

_register_kern, _unregister_kern = register, unregister  # noqa: F821  (fragment achter __init__.py)


def register():  # noqa: F811
    _betaald.zet_gratis_uit(__package__)  # issue 114: gratis aan? Pro zet hem netjes uit
    _register_kern()
    paneel.wegwijs.AAN[0] = False  # deze build wijst zelf de weg  # noqa: F821
    _betaald.register(__package__)


def unregister():  # noqa: F811
    _betaald.unregister()
    _unregister_kern()
