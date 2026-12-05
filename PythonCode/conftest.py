# /Volumes/KENTAH/KCLCS/Year 3 - SMT/PythonCode/conftest.py
#
# The onlineshopping/ package internally uses flat imports
#     from models import ...
# instead of relative imports
#     from .models import ...
# We cannot edit the package, so we pre-register every submodule in
# sys.modules under its bare name, pointing at the *same* module object.
# That makes `from models import CustomerType` work, and keeps CustomerType
# a single class shared between the package and the tests.


import sys
import importlib


_SUBMODULES = [
   "models",
   "discount_service",
   "delivery_service",
   "order_service",
   "shopping_cart",
]

# `models` is a leaf module — safe to import first.
import onlineshopping.models
sys.modules["models"] = onlineshopping.models


# Then import the rest, one at a time, aliasing as we go. Some of these
# depend on each other, so loop until nothing new can be imported.
_pending = [m for m in _SUBMODULES if m != "models"]
while _pending:
   _progress = False
   _still = []
   for name in _pending:
       try:
           sys.modules[name] = importlib.import_module(f"onlineshopping.{name}")
           _progress = True
       except ImportError:
           _still.append(name)
   if not _progress:
       break          # avoid an infinite loop if something is genuinely broken
   _pending = _still
