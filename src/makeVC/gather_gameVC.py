import discord
from discord.ui import Button, View
from makeVC import data_store
from makeVC.make_vc import create_voice_channel

# 空の部屋を探し、その部屋のroom_numberを返す関数
def get_empty_room_number():
    for room in data_store.rooms:
        if room["status"] == "empty":
            room["status"] = "full"  # 空の部屋をfullに更新
            return room["room_number"]  # 空の部屋のroom_numberを返す
    return "No empty rooms available."  # 空の部屋がない場合


class MakeGameVCView(View):

    # ボタン1
    @discord.ui.button(label="A", style=discord.ButtonStyle.green, custom_id="MakeVCView_1")
    async def button_callback_1(self, interaction: discord.Interaction, button: Button):
        # 今回はroom_numberとvc_nameは別で管理する。
        room_number = get_empty_room_number()
        vc_name = f"A-VC{room_number}"
        await interaction.response.send_message(
            f"{vc_name}を作成しました！", ephemeral=True
        )
        await create_voice_channel(interaction, vc_name, room_number, 99)

    # ボタン2
    @discord.ui.button(label="B", style=discord.ButtonStyle.blurple, custom_id="MakeVCView_2")
    async def button_callback_2(self, interaction: discord.Interaction, button: Button):
        room_number = get_empty_room_number()
        vc_name = f"B-VC{room_number}"
        await interaction.response.send_message(
            f"{vc_name}を作成しました！", ephemeral=True
        )
        await create_voice_channel(interaction, vc_name, room_number, 99)
        
    # ボタン3
    @discord.ui.button(label="C", style=discord.ButtonStyle.red, custom_id="MakeVCView_3")
    async def button_callback_3(self, interaction: discord.Interaction, button: Button):
        room_number = get_empty_room_number()
        vc_name = f"C-VC{room_number}"
        await interaction.response.send_message(
            f"{vc_name}を作成しました！", ephemeral=True
        )
        await create_voice_channel(interaction, vc_name, room_number, 99)
        
    # ボタン4
    @discord.ui.button(label="D", style=discord.ButtonStyle.gray, custom_id="MakeVCView_4")
    async def button_callback_4(self, interaction: discord.Interaction, button: Button):
        room_number = get_empty_room_number()
        vc_name = f"D-VC{room_number}"
        await interaction.response.send_message(
            f"{vc_name}を作成しました！", ephemeral=True
        )
        await create_voice_channel(interaction, vc_name, room_number, 99)
                

async def make_gameVC(bot, channel_id):
    channel = bot.get_channel(channel_id)
    view = MakeGameVCView(timeout=None)
    bot.add_view(view)
    # チャンネルの最新メッセージを取得
    message= [message async for message in channel.history(limit=2)]
    # メッセージが存在するか確認。なければ新しく作り、あれば何もしない。
    if not message:
        embed = discord.Embed(
        title="募集作成",  # Embedのタイトル
        description="ボタンをクリックして新しく作成する部屋を選んでね！",  # Embedの説明テキスト
        color=discord.Color.blue(),  # Embedのサイドバーの色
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
