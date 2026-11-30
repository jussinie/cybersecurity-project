from django.contrib.auth.backends import ModelBackend
from django.core.cache import cache

MAX_ATTEMPTS = 3
LOCKOUT_SECONDS = 10 * 60

class LockoutBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None:
            return None
        key = f'login_fail:{username.lower()}'
        print(f'{key} -> {cache.get(key)}')

        if cache.get(key, 0) >= MAX_ATTEMPTS:
            print(f'Account of {username} locked for {LOCKOUT_SECONDS} seconds')
            return None

        user = super().authenticate(request, username=username, password=password, **kwargs)
        if user is None:
            try:
                cache.incr(key)
                if (cache.get(key) == 3):
                    print(f'Account of {username} locked for {LOCKOUT_SECONDS} seconds')
            except ValueError:
                cache.set(key, 1, LOCKOUT_SECONDS)

        else:
            cache.delete(key)
            print(f'Cache for user {username} cleared')
        return user

        