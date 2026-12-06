from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from ..core import UrlTemplate, param


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://{customer-domain}/maestro/api"
    customer_domain: str = "customer-domainDefaultValue"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(
            base_url=self.base_url, path=path, variables=[param[str]("customer-domain", self.customer_domain)]
        )
