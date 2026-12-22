from typing import Any

import requests
from scion_sdk.exceptions import ApiError, AuthError


class BaseApiClient:
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} base_url={self.base_url!r}>"

    def _request(
        self,
        method: str,
        endpoint: str,
        data: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        form: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        """Send one request: ``data`` as JSON, ``form`` as a form submission."""
        url = f"{self.base_url}{endpoint}"
        headers = self.headers
        if form is not None:
            headers = {k: v for k, v in headers.items() if k.lower() != "content-type"}
        try:
            response = requests.request(
                method,
                url,
                headers=headers,
                json=data,
                data=form,
                params=params,
                timeout=30,
            )
            if response.status_code == 401:
                raise AuthError("Owncast authentication was rejected")
            response.raise_for_status()
            if response.text:
                try:
                    return response.json()
                except Exception:
                    return {"status": "success", "text": response.text}
            return {"success": True}
        except requests.exceptions.RequestException as e:
            raise ApiError(f"API request failed: {type(e).__name__}") from e
