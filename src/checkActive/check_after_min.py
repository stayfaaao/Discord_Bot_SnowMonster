import asyncio
from datetime import datetime, timedelta
from checkActive.active_list_manager import download_file, update_file
from config import(
    client_server_active_list_id
)


async def check_after_15_min(bot, user_id, channel_id, user_vc_join_time):
    wait_minute = 15
    # 30分待機
    await asyncio.sleep(wait_minute * 60)

    # 30分後、まだ同じVCにいるか確認
    record = user_vc_join_time.get(user_id)
    if record is None:
        # 既にVCを抜けている or 記録が更新されている場合は何もしない
        return

    # 同じチャンネルに居て、join_timeから特定の時間以上経過しているか確認
    time_diff = datetime.utcnow() - record["join_time"]
    if record["channel_id"] == channel_id and time_diff >= timedelta(minutes=wait_minute):
        # ここでdataを0に更新
        data = download_file(client_server_active_list_id, "client_server_active_list.json")
        user_id_str = str(user_id)
        if user_id_str in data:
            data[user_id_str] = 0
            update_file(data, "client_server_active_list.json", client_server_active_list_id)
            print(f"{user_id}の値を0に更新しました（{wait_minute}分VC滞在）")