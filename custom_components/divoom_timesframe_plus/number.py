from homeassistant.components.number import NumberEntity, NumberMode
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.helpers.device_registry import DeviceInfo
from . import DOMAIN, request

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([FrameNumber(hass, entry, key, name, command, field, low, high) for key,name,command,field,low,high in [('Brightness','Displayhelligkeit','Channel/SetBrightness','Brightness',0,100),('ClockId','Uhrendesign auswählen','Channel/SetClockSelectId','ClockId',1,65535)]])

class FrameNumber(CoordinatorEntity, NumberEntity):
    _attr_has_entity_name = True
    _attr_native_step = 1
    def __init__(self,hass,entry,key,name,command,field,low,high):
        super().__init__(hass.data[DOMAIN][entry.entry_id]); self.entry=entry; self.key=key; self.command=command; self.field=field
        self._attr_name=name; self._attr_unique_id=f'{entry.data["device_id"]}_{key}_control'; self._attr_native_min_value=low; self._attr_native_max_value=high
        self._attr_mode=NumberMode.SLIDER if key=='Brightness' else NumberMode.BOX
        self._attr_device_info=DeviceInfo(identifiers={(DOMAIN,str(entry.data['device_id']))})
    @property
    def native_value(self):
        return self.coordinator.data.get(self.key)
    async def async_set_native_value(self,value):
        await request(self.hass,self.entry.data['host'],{'Command':self.command,self.field:int(value)})
        await self.coordinator.async_request_refresh()
