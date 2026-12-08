from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.helpers.device_registry import DeviceInfo
from . import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([FrameSensor(coordinator, entry, key, name) for key,name in [('Brightness','Helligkeit (API)'),('ClockId','Uhrendesign-ID')]])

class FrameSensor(CoordinatorEntity, SensorEntity):
    _attr_has_entity_name = True
    def __init__(self, coordinator, entry, key, name):
        super().__init__(coordinator)
        self.key = key
        self._attr_name = name
        self._attr_unique_id = f'{entry.data["device_id"]}_{key}'
        self._attr_device_info = DeviceInfo(identifiers={(DOMAIN,str(entry.data['device_id']))},name='Divoom TimesFrame',manufacturer='Divoom',model='TimesFrame')
    @property
    def native_value(self):
        return self.coordinator.data.get(self.key)
