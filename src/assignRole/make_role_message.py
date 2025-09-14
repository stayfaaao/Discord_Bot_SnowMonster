import discord
from discord.ui import Button, View
from actionLimitCheck import limitCheck
from config import (
role_1_id,
role_2_id,
role_3_id,
role_4_id,
role_5_id,
role_6_id,
role_7_id,
role_7_1_id,
role_8_id
)


class RoleAssignView(View):
    
    # ボタン1
    @discord.ui.button(label="AA", style=discord.ButtonStyle.green, custom_id="RoleAssignView_1")
    async def button_callback_1(self, interaction: discord.Interaction, button: Button):
        if not await limitCheck(interaction):
            return  # アクション回数が上限に達しているなら、ここで処理を停止
        guild = interaction.guild
        user = interaction.user
        role = guild.get_role(role_1_id)
        # ユーザーがすでにロールを持っているか確認
        if role in user.roles:
            await interaction.response.send_message(
                f"すでに{role.mention}を持っているので{role.mention}を外します！", ephemeral=True
            )
            # ロールを外す
            await user.remove_roles(role)
            return
        await user.add_roles(role)
        await interaction.response.send_message(
            f"{role.mention}を付与しました！", ephemeral=True
        )
        print(f"{role.name}を{user.name}に付与しました")

    # ボタン2
    @discord.ui.button(label="BB", style=discord.ButtonStyle.green, custom_id="RoleAssignView_2")
    async def button_callback_2(self, interaction: discord.Interaction, button: Button):
        if not await limitCheck(interaction):
            return 
        guild = interaction.guild
        user = interaction.user
        role = guild.get_role(role_2_id)
        if role in user.roles:
            await interaction.response.send_message(
                f"すでに{role.mention}を持っているので{role.mention}を外します！", ephemeral=True
            )
            await user.remove_roles(role)
            return
        await user.add_roles(role)
        await interaction.response.send_message(
            f"{role.mention}を付与しました！", ephemeral=True
        )
        print(f"{role.name}を{user.name}に付与しました")

    # ボタン3
    @discord.ui.button(label="CC", style=discord.ButtonStyle.green, custom_id="RoleAssignView_3")
    async def button_callback_3(self, interaction: discord.Interaction, button: Button):
        if not await limitCheck(interaction):
            return 
        guild = interaction.guild
        user = interaction.user
        role = guild.get_role(role_3_id)
        if role in user.roles:
            await interaction.response.send_message(
                f"すでに{role.mention}を持っているので{role.mention}を外します！", ephemeral=True
            )
            await user.remove_roles(role)
            return
        await user.add_roles(role)
        await interaction.response.send_message(
            f"{role.mention}を付与しました！", ephemeral=True
        )
        print(f"{role.name}を{user.name}に付与しました")
        
    # ボタン4
    @discord.ui.button(label="DD", style=discord.ButtonStyle.blurple, custom_id="RoleAssignView_4")
    async def button_callback_4(self, interaction: discord.Interaction, button: Button):
        if not await limitCheck(interaction):
            return 
        guild = interaction.guild
        user = interaction.user
        role = guild.get_role(role_4_id)
        if role in user.roles:
            await interaction.response.send_message(
                f"すでに{role.mention}を持っているので{role.mention}を外します！", ephemeral=True
            )
            await user.remove_roles(role)
            return
        await user.add_roles(role)
        await interaction.response.send_message(
            f"{role.mention}を付与しました！", ephemeral=True
        )
        print(f"{role.name}を{user.name}に付与しました")
        
    # ボタン5
    @discord.ui.button(label="EE", style=discord.ButtonStyle.blurple, custom_id="RoleAssignView_5")
    async def button_callback_5(self, interaction: discord.Interaction, button: Button):
        if not await limitCheck(interaction):
            return 
        guild = interaction.guild
        user = interaction.user
        role = guild.get_role(role_5_id)
        if role in user.roles:
            await interaction.response.send_message(
                f"すでに{role.mention}を持っているので{role.mention}を外します！", ephemeral=True
            )
            await user.remove_roles(role)
            return
        await user.add_roles(role)
        await interaction.response.send_message(
            f"{role.mention}を付与しました！", ephemeral=True
        )
        print(f"{role.name}を{user.name}に付与しました")
        
    # ボタン6
    @discord.ui.button(label="FF", style=discord.ButtonStyle.blurple, custom_id="RoleAssignView_6")
    async def button_callback_6(self, interaction: discord.Interaction, button: Button):
        if not await limitCheck(interaction):
            return 
        guild = interaction.guild
        user = interaction.user
        role = guild.get_role(role_6_id)
        if role in user.roles:
            await interaction.response.send_message(
                f"すでに{role.mention}を持っているので{role.mention}を外します！", ephemeral=True
            )
            await user.remove_roles(role)
            return
        await user.add_roles(role)
        await interaction.response.send_message(
            f"{role.mention}を付与しました！", ephemeral=True
        )
        print(f"{role.name}を{user.name}に付与しました")
        
    # ボタン7
    @discord.ui.button(label="GG", style=discord.ButtonStyle.blurple, custom_id="RoleAssignView_7")
    async def button_callback_7(self, interaction: discord.Interaction, button: Button):
        if not await limitCheck(interaction):
            return 
        guild = interaction.guild
        user = interaction.user
        role = guild.get_role(role_7_id)
        if role in user.roles:
            await interaction.response.send_message(
                f"すでに{role.mention}を持っているので{role.mention}を外します！", ephemeral=True
            )
            await user.remove_roles(role)
            return
        await user.add_roles(role)
        await interaction.response.send_message(
            f"{role.mention}を付与しました！", ephemeral=True
        )
        print(f"{role.name}を{user.name}に付与しました")
        
    # ボタン7.1
    @discord.ui.button(label="HH", style=discord.ButtonStyle.blurple, custom_id="RoleAssignView_7_1")
    async def button_callback_7_1(self, interaction: discord.Interaction, button: Button):
        if not await limitCheck(interaction):
            return 
        guild = interaction.guild
        user = interaction.user
        role = guild.get_role(role_7_1_id)
        if role in user.roles:
            await interaction.response.send_message(
                f"すでに{role.mention}を持っているので{role.mention}を外します！", ephemeral=True
            )
            await user.remove_roles(role)
            return
        await user.add_roles(role)
        await interaction.response.send_message(
            f"{role.mention}を付与しました！", ephemeral=True
        )
        print(f"{role.name}を{user.name}に付与しました")
        
    # ボタン8
    @discord.ui.button(label="II", style=discord.ButtonStyle.gray, custom_id="RoleAssignView_8")
    async def button_callback_8(self, interaction: discord.Interaction, button: Button):
        if not await limitCheck(interaction):
            return 
        guild = interaction.guild
        user = interaction.user
        role = guild.get_role(role_8_id)
        if role in user.roles:
            await interaction.response.send_message(
                f"すでに{role.mention}を持っているので{role.mention}を外します！", ephemeral=True
            )
            await user.remove_roles(role)
            return
        await user.add_roles(role)
        await interaction.response.send_message(
            f"{role.mention}を付与しました！", ephemeral=True
        )
        print(f"{role.name}を{user.name}に付与しました")



async def make_assign_role_message(bot, channel_id):
    channel = bot.get_channel(channel_id)
    view = RoleAssignView(timeout=None)
    bot.add_view(view)
    messages= [message async for message in channel.history(limit=2)]
    # メッセージが存在するか確認。なければ新しく作り、あれば何もしない。
    if len(messages) < 2:
        embed = discord.Embed(
        title="ロールの設定",  # Embedのタイトル
        description="ボタンを押すとロールを取得するよ！ \n既にロールを持っている場合はそのロールを外します！",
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
