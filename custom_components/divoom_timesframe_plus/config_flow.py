import ipaddress
import voluptuous as vol
from homeassistant import config_entries
from . import DOMAIN, request

class TimesFrameConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1
    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            try:
                host = str(ipaddress.IPv4Address(user_input['host']))
                data = await request(self.hass, host, {'Command':'Channel/GetClockInfo'})
                device_id = int(data['DeviceId'])
            except Exception:
                errors['base'] = 'cannot_connect'
            else:
                await self.async_set_unique_id(str(device_id))
                self._abort_if_unique_id_configured()
                return self.async_create_entry(title='Divoom TimesFrame Plus', data={'host':host,'device_id':device_id})
        return self.async_show_form(step_id='user',data_schema=vol.Schema({vol.Required('host'):str}),errors=errors)
