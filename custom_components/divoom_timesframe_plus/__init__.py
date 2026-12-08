"""Local TimesFrame integration."""
import asyncio
import logging
from datetime import timedelta
import voluptuous as vol
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.exceptions import HomeAssistantError, ConfigEntryNotReady
from homeassistant.helpers import config_validation as cv
DOMAIN = 'divoom_timesframe_plus'
_LOGGER = logging.getLogger(__name__)

async def request(hass, host, payload):
    async with asyncio.timeout(10):
        async with async_get_clientsession(hass).post(f'http://{host}:9000/divoom_api', json=payload) as response:
            response.raise_for_status()
            data = await response.json(content_type=None)
    if data.get('ReturnCode') != 0:
        raise ValueError(f'Divoom error: {data.get("ReturnCode")}')
    return data

async def async_setup_entry(hass, entry):
    async def update():
        try:
            return await request(hass, entry.data['host'], {'Command':'Channel/GetClockInfo'})
        except Exception as err:
            raise UpdateFailed(str(err)) from err
    coordinator = DataUpdateCoordinator(hass, _LOGGER, name=DOMAIN, update_method=update, update_interval=timedelta(seconds=60))
    await coordinator.async_config_entry_first_refresh()
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, ['sensor', 'number', 'button', 'text'])
    if not hass.services.has_service(DOMAIN, 'send_text'):
        async def send_text(call):
            entries = hass.config_entries.async_entries(DOMAIN)
            active = [e for e in entries if e.entry_id in hass.data.get(DOMAIN,{})]
            if len(active) != 1:
                raise HomeAssistantError('Exactly one active TimesFrame is required')
            target = active[0]
            try:
                await request(hass, target.data['host'], {'Command':'Danmaku/SendText','DeviceId':target.data['device_id'],'Text':call.data['text'],'TextColor':call.data['color'],'UserId':1})
            except Exception as err:
                raise HomeAssistantError(str(err)) from err
        hass.services.async_register(DOMAIN, 'send_text', send_text, schema=vol.Schema({vol.Required('text'):cv.string,vol.Optional('color',default='#00FF00'):vol.Match(r'^#[0-9a-fA-F]{6}$')}))
    return True

async def async_unload_entry(hass, entry):
    if not await hass.config_entries.async_unload_platforms(entry, ['sensor', 'number', 'button', 'text']):
        return False
    hass.data[DOMAIN].pop(entry.entry_id)
    if not hass.data[DOMAIN]:
        hass.services.async_remove(DOMAIN, 'send_text')
    return True
