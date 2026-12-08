from homeassistant.components.text import TextEntity
from homeassistant.helpers.device_registry import DeviceInfo
from . import DOMAIN, request

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([FrameText(entry)])

class FrameText(TextEntity):
    _attr_has_entity_name=True
    _attr_name='Textnachricht'
    _attr_native_max=255
    _attr_native_value=''
    def __init__(self,entry):
        self.entry=entry; self._attr_unique_id=f'{entry.data["device_id"]}_message'; self._attr_device_info=DeviceInfo(identifiers={(DOMAIN,str(entry.data['device_id']))})
    async def async_set_value(self,value):
        await request(self.hass,self.entry.data['host'],{'Command':'Danmaku/SendText','DeviceId':self.entry.data['device_id'],'Text':value,'TextColor':'#00FF00','UserId':1})
        self._attr_native_value=value; self.async_write_ha_state()
