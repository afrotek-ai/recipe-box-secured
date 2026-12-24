"""Extension objects live here, created without an app.

The same three steps for every extension: a module-level object here,
init_app(app) in the factory, settings from the config class.
"""

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate  # NEW
from flask_caching import Cache
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address


db = SQLAlchemy()
migrate = Migrate()  # NEW -  creates a global helper object, similar to db = SQLAlchemy().
cache = Cache()
limiter = Limiter(key_func=get_remote_address)

