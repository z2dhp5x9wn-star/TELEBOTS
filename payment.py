from utils import http_client, config
from modules import access, logger

async def handle_callback(event):
    user = await event.get_sender()
    title = event.message.text.split("\n")[0]
    data = {"user_id": user.id, "username": user.username, "movie_title": title, "amount": 3500}
    http_client.post(f"{config.PAYMENT_URL}/pay", data, headers={"X-LUCI-TOKEN": config.SECRET})
    await event.answer("Payment started, check your phone.")

def handle_webhook(data):
    if data.get("status") == "successful":
        access.add_member(data["user_id"])
        logger.log_transaction(data)
