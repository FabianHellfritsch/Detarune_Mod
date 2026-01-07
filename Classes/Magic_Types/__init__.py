import os
import importlib

# Get all Python files in the folder (excluding __init__.py)
module_files = [f[:-3] for f in os.listdir(os.path.dirname(__file__)) if f.endswith(".py") and f != "__init__.py"]

# Import each module dynamically
for module in module_files:
    imported_module = importlib.import_module(f".{module}", package=__name__)
    globals().update({name: cls for name, cls in vars(imported_module).items() if isinstance(cls, type)})

# Optional: Define __all__
__all__ = list(globals().keys())