"""Supabase Auth and REST access. Each user request carries their own JWT."""
import requests


class Store:
    def __init__(self, url, key):
        self.url = url.rstrip("/")
        self.key = key

    def request(self, method, path, token=None, **kwargs):
        headers = {"apikey": self.key, "Authorization": f"Bearer {token or self.key}"}
        headers.update(kwargs.pop("headers", {}))
        response = requests.request(method, self.url + path, headers=headers, timeout=20, **kwargs)
        if not response.ok:
            # Avoid printing credentials or backend diagnostics into the public UI.
            raise RuntimeError("The service could not complete the request. Check your credentials, connection, and database setup.")
        return response.json() if response.content else None

    def login(self, email, password):
        return self.request("POST", "/auth/v1/token?grant_type=password",
                            json={"email": email, "password": password})

    def list_saved(self, token):
        return self.request("GET", "/rest/v1/applications?select=*", token)

    def save(self, token, user_id, listing_id, status, next_step):
        return self.request("POST", "/rest/v1/applications?on_conflict=user_id,listing_id", token,
                            headers={"Prefer": "resolution=merge-duplicates,return=minimal"},
                            json={"user_id": user_id, "listing_id": listing_id,
                                  "status": status, "next_step": next_step})

    def delete(self, token, listing_id):
        return self.request("DELETE", "/rest/v1/applications", token,
                            params={"listing_id": f"eq.{listing_id}"})
