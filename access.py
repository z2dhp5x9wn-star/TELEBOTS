from utils import http_client, config
def add_member(user_id):
 http_client.post(f"{config.ACCESS_URL}/grant-access", {"user_id": user_id}, headers={"X-LUCI-TOKEN": config.SECRET})
