from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration. Secrets come from environment only."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"  # development | staging | production
    app_name: str = "Open RACI Manager"
    api_port: int = 8000

    database_url: str = "postgresql+psycopg://raci_app:dev-only-not-a-secret@localhost:5432/raci_dev"
    migration_database_url: str = "postgresql+psycopg://raci_owner:dev-only-not-a-secret@localhost:5432/raci_dev"

    # Dev-only identity adapter — MUST be disabled outside development.
    auth_local_accounts: bool = True
    dev_identity_header: str = "X-Dev-User-Id"

    @property
    def is_development(self) -> bool:
        return self.app_env == "development"

    def validate_auth_config(self) -> None:
        """Fail closed: local accounts are forbidden outside dev."""
        if self.auth_local_accounts and not self.is_development:
            raise RuntimeError(
                "AUTH_LOCAL_ACCOUNTS is enabled outside development; "
                "refusing to start (deployed environments require OIDC)."
            )


settings = Settings()
