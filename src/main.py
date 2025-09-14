import discord
import asyncio
from discord.ext import commands
from datetime import datetime, time, timedelta
from makeVC import data_store
from config import (
    bot_token,
    target_guild_id,
    bot_playing_game_name,
    make_GameVC_ch_id,
    assign_role_message_ch_id,
    free_roomVC_ch_id,
    rule_check_ch_id
)
from makeVC.gather_gameVC import make_gameVC
from makeVC.freeroomVC import make_freeroomVC
from assignRole.make_role_message import make_assign_role_message
from checkRole.setCheckRoleView import checkRoleSet
from checkActive.active_filter import active_filter
from makeVC.delete_empty_vc import delete_vc_if_empty_for_30_sec
from checkActive.active_list_manager import list_add, list_delete, list_update
from checkActive.check_after_min import check_after_15_min
from assignRuleOK.make_rule_ok_message import make_rule_ok_message


# Intentsを設定
intents = discord.Intents.default()
intents.members = True
intents.messages = True
intents.message_content = True
intents.voice_states = True

# Botのインスタンスを作成
bot = commands.Bot(
    command_prefix="!", activity=discord.Game(bot_playing_game_name), intents=intents
)


@bot.event
async def on_ready():
    print("起動完了")
    await bot.tree.sync()  # スラッシュコマンドを同期
    await make_gameVC(bot, make_GameVC_ch_id)
    await make_assign_role_message(bot, assign_role_message_ch_id)
    await make_rule_ok_message(bot, rule_check_ch_id)
    await make_freeroomVC(bot, free_roomVC_ch_id)
    await checkRoleSet(bot, assign_role_message_ch_id)
    # Botが起動したら23:59にイベントを実行するタスクを開始
    # この機能は特定のトリガーで引き起こされるイベントとして処理を行うように設計する必要はない
    # そのため、特定の時間になったら機能するような常駐タスクとして存在させ続ければいい。
    bot.loop.create_task(daily_event_task())

 
# /filter 60 でその期間以上サーバーに参加していないユーザーをリストアップ
@bot.tree.command(name="filterfile", description="指定した日数の期間サーバーに参加していないユーザーをリストアップ（管理者限定コマンド）")
async def run_filter(interaction: discord.Interaction, days: int):
    await active_filter(interaction, days)
    
@bot.event
async def on_voice_state_update(member, before, after):
    # メンバーがVCから離れた場合
    if before.channel and (after.channel is None or after.channel != before.channel):
        # VCが空になった瞬間の時刻を記録
        if len(before.channel.members) == 0:
            data_store.empty_vc_timestamps[before.channel.id] = discord.utils.utcnow()
            asyncio.create_task(delete_vc_if_empty_for_30_sec(before.channel))
    # メンバーがボタンを押して作成するVCに参加した場合
    if after.channel and after.channel.id in data_store.empty_vc_timestamps:
        # VCに誰かがいる場合は、削除のスケジュールをキャンセル
        if len(after.channel.members) > 0:
            data_store.empty_vc_timestamps.pop(after.channel.id, None)
    
    #　ここからはactive_filterを見るためのVC確認
    # VCに参加した場合（before.channelはNone、after.channelはVCがある）
    if before.channel is None and after.channel is not None:
        # 現在時刻を記録
        user_vc_join_time = {}  # {user_id: {"channel_id": int, "join_time": datetime}}
        user_vc_join_time[member.id] = {
            "channel_id": after.channel.id,
            "join_time": datetime.utcnow()
        }
        # 15分後にチェックするタスクを起動
        asyncio.create_task(check_after_15_min(bot, member.id, after.channel.id, user_vc_join_time))


async def daily_event_task():
    while True:
        now = datetime.now()
        target = datetime.combine(now.date(), time(23, 55))
        
        # もし現在時間が23:59過ぎていた場合、翌日の23:59をターゲットにする
        if now > target:
            target += timedelta(days=1)

        # 次の23:59までの待機時間を計算
        wait_seconds = (target - now).total_seconds()
        await asyncio.sleep(wait_seconds)

        # ここにイベント時に実行したいコードを書く
        await list_add(bot, guild_id=target_guild_id)
        await list_delete(bot, guild_id=target_guild_id)
        await list_update(bot, guild_id=target_guild_id)
        
        # イベント実行後、翌日の23:59までスリープするためループ継続



# config.py内で指定したボットのトークンで実行
bot.run(bot_token)