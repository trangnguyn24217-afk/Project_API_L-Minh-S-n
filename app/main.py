from app.core.config import settings

print(settings.DATABASE_URL)
print(settings.SECRET_KEY)
print(settings.JWT_ALGORITHM)
print(settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)