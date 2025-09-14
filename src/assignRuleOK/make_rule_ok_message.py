import discord
from discord.ui import Button, View
from actionLimitCheck import limitCheck
from config import(
    rule_ok_role_id
)

class RuleCheckView(View):
    @discord.ui.button(label="ルールOK", style=discord.ButtonStyle.red, custom_id="RuleOK")
    async def rule_ok(self, interaction: discord.Interaction, button: Button):
        if not await limitCheck(interaction):
            return 
        guild = interaction.guild
        user = interaction.user
        role = guild.get_role(rule_ok_role_id)
        if role in user.roles:
            await interaction.response.send_message(
                f"すでに{role.mention}になっています！", ephemeral=True
            )
            # await user.remove_roles(role)
            return
        await user.add_roles(role)
        await interaction.response.send_message(
            f"ルールの確認ありがとうございます！\nロール{role.mention}を付与しました！", ephemeral=True
        )
        print(f"{role.name}を{user.name}に付与しました")


async def make_rule_ok_message(bot, channel_id):
    channel = bot.get_channel(channel_id)
    view = RuleCheckView(timeout=None)
    bot.add_view(view)
    messages= [message async for message in channel.history(limit=2)]
    # メッセージが存在するか確認。なければ新しく作り、あれば何もしない。
    if len(messages) < 2:
        embed = discord.Embed(
        title="サーバールールに同意していただける方は下のボタンを押してください！",  # Embedのタイトル
        # description="",
        color=discord.Colour.blue(),  # Embedのサイドバーの色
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