from homeassistant.components.button import ButtonEntity
from homeassistant.helpers.device_registry import DeviceInfo
from . import DOMAIN, request

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([PowerButton(entry, on) for on in (True,False)])

class PowerButton(ButtonEntity):
    _attr_has_entity_name=True
    def __init__(self,entry,on):
        self.entry=entry; self.on=on; self._attr_name='Display einschalten' if on else 'Display ausschalten'; self._attr_unique_id=f'{entry.data["device_id"]}_power_{on}'; self._attr_device_info=DeviceInfo(identifiers={(DOMAIN,str(entry.data['device_id']))})
    async def async_press(self):
        await request(self.hass,self.entry.data['host'],{'Command':'Channel/OnOffScreen','OnOff':int(self.on)})
        await self.hass.data[DOMAIN][self.entry.entry_id].async_request_refresh()
