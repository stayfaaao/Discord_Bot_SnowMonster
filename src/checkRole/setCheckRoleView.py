import discord
from discord.ui import Button, View
from actionLimitCheck import limitCheck

async def checkRoleSet(bot, channel_id):
    channel = bot.get_channel(channel_id)
    view = MyButtonViewCheckRole(timeout=None)
    bot.add_view(view)
    # チャンネルの最新メッセージを取得
    messages= [message async for message in channel.history(limit=2)]
    # メッセージが存在するか確認。なければ新しく作り、あれば何もしない。
    if len(messages) < 2:
        embed = discord.Embed(
            title="現在の自分のロールを確認",  # Embedのタイトル
            color=discord.Color.blue(),  # Embedのサイドバーの色
        )

        # 画像のURLを指定してEmbedに画像を追加
        thumbnail_url = "null"
        embed.set_thumbnail(url=thumbnail_url)
        print("test: 2つメッセージなし")
        await channel.send(
            embed=embed, view=view
        )
        return
    print("test: メッセージあるから作らない")


class MyButtonViewCheckRole(View):
    
    # ボタン1
    @discord.ui.button(label="確認する", style=discord.ButtonStyle.blurple, custom_id="checkRole1")
    async def button_callback_1(self, interaction: discord.Interaction, button: Button):
        
        if not await limitCheck(interaction):
            return  # アクション回数が上限に達しているなら、ここで処理を停止
        
        # インタラクションを行ったユーザーのロールを取得
        member = (
            interaction.user
            if isinstance(interaction.user, discord.Member)
            else interaction.member
        )
        # ロールの確認を実行したユーザーのユーザー名と識別子を出力
        user = interaction.user
        print(f"ロールの確認を実行したユーザー: {user.name}#{user.discriminator}")

        
        # "@everyone" 以外のロール名をメンションとしてリストにする
        # [::-1] スライスを使用してリストを逆順に。
        roles_mentions = [role.mention for role in member.roles if role.name != "@everyone"][::-1]
        roles_message = " \n".join(roles_mentions) if roles_mentions else "ロールがありません"

        await interaction.response.send_message(
            f"＜あなたのロール＞ \n{roles_message}", ephemeral=True
        )
