Never-cache policy


POST /register, POST /login
Must never be cached because they handle credentials and tokens. Caching could expose sensitive auth data or replay someone else’s response.

Any token or auth-related responses
Must not be cached for the same reason: they are user-specific and sensitive.

GET /recipes/<id>, PATCH /recipes/<id>
Must not be cached because they are per-recipe and per-user. Different users may have different visibility/permissions for the same id, and reads here should reflect changes (PATCH/DELETE) immediately, without waiting for a cache timeout.


For the favorites feature, I chose rate limiting on POST /recipes/<recipe_id>/favorite instead of caching GET /recipes/favorites.


GET /recipes/favorites is a relatively cheap query (join from favorites to recipes for one user), so caching would add complexity (per-user cache keys and invalidation on every favorite/unfavorite) for a small performance gain.

Rate limiting directly protects the write side from buggy clients or bots that might spam the favorite endpoint, preventing useless database work and helping the app stay responsive under abuse.
I verified the limit by hammering the endpoint from PowerShell and observing real 429 responses in the logs and client output.

The trade-off is that I don’t speed up repeated reads of /recipes/favorites, but I keep the logic simpler and avoid freshness/invalidation bugs on user-specific cached data.

