from utils import http_client, config
def log_transaction(data):
 http_client.post(f"{config.LOGGER_URL}/log", data, headers={"X-LUCI-TOKEN": config.SECRET})
