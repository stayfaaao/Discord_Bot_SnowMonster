import discord
from discord.ui import Button, View
from makeVC import data_store
from makeVC.make_vc import create_voice_channel

# FreeRoomは名前によって違いを付けない

class MakeGameVCView(View):

    # ボタン1
    @discord.ui.button(label="2人部屋", style=discord.ButtonStyle.blurple, custom_id="FreeRoomVCView_1")
    async def button_callback_1(self, interaction: discord.Interaction, button: Button):
        vc_name = f"FreeRoom(2人)"
        await interaction.response.send_message(
            f"{vc_name}を作成しました！", ephemeral=True
        )
        # 今回room_numberを絶対に渡さないといけないので、null値である0を必ず渡す。
        room_number = int(0)
        await create_voice_channel(interaction, vc_name, room_number, 2)

    # ボタン2
    @discord.ui.button(label="3人部屋", style=discord.ButtonStyle.blurple, custom_id="FreeRoomVCView_2")
    async def button_callback_2(self, interaction: discord.Interaction, button: Button):
        vc_name = f"FreeRoom(3人)"
        await interaction.response.send_message(
            f"{vc_name}を作成しました！", ephemeral=True
        )
        room_number = int(0)
        await create_voice_channel(interaction, vc_name, room_number, 3)

    # ボタン3
    @discord.ui.button(label="5人部屋", style=discord.ButtonStyle.blurple, custom_id="FreeRoomVCView_3")
    async def button_callback_3(self, interaction: discord.Interaction, button: Button):
        vc_name = f"FreeRoom(5人)"
        await interaction.response.send_message(
            f"{vc_name}を作成しました！", ephemeral=True
        )
        room_number = int(0)
        await create_voice_channel(interaction, vc_name, room_number, 5)

    # ボタン4
    @discord.ui.button(label="人数無制限", style=discord.ButtonStyle.blurple, custom_id="FreeRoomVCView_4")
    async def button_callback_4(self, interaction: discord.Interaction, button: Button):
        vc_name = f"FreeRoom"
        await interaction.response.send_message(
            f"{vc_name}を作成しました！", ephemeral=True
        )
        room_number = int(0)
        await create_voice_channel(interaction, vc_name, room_number, 99)


async def make_freeroomVC(bot, channel_id):
    channel = bot.get_channel(channel_id)
    view = MakeGameVCView(timeout=None)
    bot.add_view(view)
    # チャンネルの最新メッセージを取得
    message= [message async for message in channel.history(limit=1)]
    # メッセージが存在するか確認。なければ新しく作り、あれば何もしない。
    if not message:
        embed = discord.Embed(
        title="FreeRoom作成",  # Embedのタイトル
        description="ボタンをクリックして新しく作成する部屋を選んでね！",  # Embedの説明テキスト
        color=discord.Color.green(),  # Embedのサイドバーの色
        )
        # 画像のURLを指定してEmbedに画像を追加
        thumbnail_url = "null"
        embed.set_thumbnail(url=thumbnail_url)
        print("test: メッセージなし")
        await channel.send(
            embed=embed, view=view
        )
        return
    print("test: メッセージあるから作らない")
