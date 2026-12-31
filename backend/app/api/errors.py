"""Generic API error rendered as application/problem+json.

Distinct from services.publish.PublishError so non-publish
endpoints don't emit a misleading "Publish failed" title.
"""


class ApiError(Exception):
    def __init__(self, status_code: int, detail: str):
        super().__init__(detail)
        self.status_code = status_code
        self.detail = detail
