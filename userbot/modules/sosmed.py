from userbot import *

__MODULE__ = "ꜱᴏꜱᴍᴇᴅ"
__HELP__ = f"""
<b>『 bantuan untuk sosmed 』</b>

  <b>• perintah:</b> <code>{PREFIX[0]}sosmed</code> [link]
  <b>• penjelasan:</b> untuk mendownload media dari facebook/tiktok/instagram/twitter/youtube
"""


@CB.UBOT("sosmed", sudo=False)
async def _(client, message):
    await sosmed_cmd(client, message)
