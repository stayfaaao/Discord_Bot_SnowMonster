import discord
import asyncio
from . import data_store

async def delete_vc_if_empty_for_30_sec(vc: discord.VoiceChannel):
    """VCが30秒間空だった場合に削除する"""
    await asyncio.sleep(30)
    # VCが削除されていないか、まだ存在しているかチェック
    if vc not in vc.guild.voice_channels:
        return
    # VCが常設だった場合にタイムスタンプから消す
    if vc.id not in data_store.room_user_mapping:
        data_store.empty_vc_timestamps.pop(vc.id, None)
    # 30秒後もVCが空で、作成したVCのリストにidが存在しない場合はVCを削除
    if len(vc.members) == 0 and vc.id in data_store.room_user_mapping:
        await vc.delete()
        print(f"{vc.name}が30秒間誰もいなかったため、削除されました。")
        # 削除後はタイムスタンプ、vc管理データからも削除
        data_store.empty_vc_timestamps.pop(vc.id, None)
        del data_store.room_user_mapping[
            vc.id
        ] 
        # 使用後の部屋の状態を空にする
        for rooms in data_store.rooms:
            # 指定されたidが部屋のidと一致するかチェック
            if rooms["id"] == vc.id:
                # 部屋の状態をemptyに更新
                rooms["status"] = "empty"
                print(
                    f"Room {rooms['room_number']} reset to empty with original id {rooms['id']}"
                )
                break  # 更新後はループを抜ける