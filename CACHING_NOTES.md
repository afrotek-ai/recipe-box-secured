Never-cache policy


POST /register, POST /login
Must never be cached because they handle credentials and tokens. Caching could expose sensitive auth data or replay someone else’s response.

Any token or auth-related responses
Must not be cached for the same reason: they are user-specific and sensitive.

GET /recipes/<id>, PATCH /recipes/<id>
Must not be cached because they are per-recipe and per-user. Different users may have different visibility/permissions for the same id, and reads here should reflect changes (PATCH/DELETE) immediately, without waiting for a cache timeout.

