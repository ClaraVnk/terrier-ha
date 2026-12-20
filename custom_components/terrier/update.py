"""Updates, where Home Assistant shows them.

A user, 2026-12-20: « savoir qu'il y a une mise à jour et pouvoir la faire
depuis l'interface HA ». Each rabbit that can be updated gets an update
entity: what it runs, and whether the Terrier has newer for it (its
firmware, or Terrier OS on a Karotz). The install button is there only when
the token may press it: a limited token whose owner ticked "install its
updates" on the Terrier. Any other token still sees the update, and its
link leads to the rabbit's page, where the owner installs it. The update
is always the owner's own click, here or there; nothing installs by itself.
"""

from __future__ import annotations

from typing import Any

from homeassistant.components.update import UpdateEntity, UpdateEntityFeature
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import TerrierConfigEntry
from .api import TerrierError, TerrierOffline
from .entity import TerrierEntity, add_per_rabbit


async def async_setup_entry(
    hass: HomeAssistant,
    entry: TerrierConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    def build(c, mac: str, r: dict[str, Any]) -> list:
        fw = r.get("firmware")
        if not isinstance(fw, dict) or not fw.get("updatable"):
            return []
        out = [TerrierFirmware(c, mac)]
        if fw.get("os") is not None:
            out.append(TerrierOS(c, mac))
        return out

    add_per_rabbit(entry, async_add_entities, build)


class _TerrierUpdate(TerrierEntity, UpdateEntity):
    _key = ""

    def __init__(self, coordinator, mac: str) -> None:
        super().__init__(coordinator, mac, self._key)
        self._attr_translation_key = self._key

    @property
    def fw(self) -> dict[str, Any]:
        fw = self.rabbit.get("firmware")
        return fw if isinstance(fw, dict) else {}

    @property
    def supported_features(self) -> UpdateEntityFeature:
        # Pressing it needs the token's update box (coordinator.acts).
        if "update" in (self.coordinator.acts or ()):
            return UpdateEntityFeature.INSTALL
        return UpdateEntityFeature(0)

    @property
    def release_url(self) -> str:
        return f"{self.coordinator.client.base_url}/rabbit/{self._mac}"

    async def _press(self, call) -> None:
        try:
            await call(self._mac)
        except TerrierOffline as err:
            raise HomeAssistantError(f"the rabbit is not connected: {err}") from err
        except TerrierError as err:
            raise HomeAssistantError(str(err)) from err
        await self.coordinator.async_request_refresh()


class TerrierFirmware(_TerrierUpdate):
    """Naboot on a Nabaztag/tag, the client on a Karotz or a TagTagTag."""

    _key = "firmware"

    @property
    def installed_version(self) -> str | None:
        return self.fw.get("version") or None

    @property
    def latest_version(self) -> str | None:
        offer = self.fw.get("offer") or {}
        if offer.get("ok") and offer.get("name"):
            return str(offer["name"])
        return self.installed_version

    @property
    def title(self) -> str | None:
        return (self.fw.get("offer") or {}).get("label") or None

    async def async_install(
        self, version: str | None, backup: bool, **kwargs: Any
    ) -> None:
        await self._press(self.coordinator.client.update)


class TerrierOS(_TerrierUpdate):
    """Terrier OS under a Karotz's client."""

    _key = "terrier_os"

    @property
    def installed_version(self) -> str | None:
        return self.fw.get("os") or None

    @property
    def latest_version(self) -> str | None:
        return self.fw.get("os_offer") or self.installed_version

    async def async_install(
        self, version: str | None, backup: bool, **kwargs: Any
    ) -> None:
        await self._press(self.coordinator.client.os_update)
