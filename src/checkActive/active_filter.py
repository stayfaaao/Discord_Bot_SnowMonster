from checkActive.active_list_manager import download_file
from config import(
    client_server_active_list_id
)

async def active_filter(interaction, days):
    # まずデフェアしておく。これで長時間かかった時に待てるようになる。
    await interaction.response.defer(ephemeral=True)
    print("active_filterが使用されました")
    data = download_file(client_server_active_list_id, "client_server_active_list.json")

    # days以上の値を持つキーを取得
    filtered_users = {key: value for key, value in data.items() if value > days}

    # メッセージ生成
    base_message = f"""「{days}」日以上活動が確認されていないメンバーのリスト

活動の基準は以下の通りです
・チャットルームへのチャットを行ったかどうか。
・VCへの参加があったかどうか。

ユーザー：活動していない日数
"""
    message_chunks = []
    current_message = base_message

    # filtered_usersを元にメッセージに追加
    for user_id, inactive_days in filtered_users.items():
        user_line = f"<@{user_id}> : 「{inactive_days}」\n"

        # 2000文字を超える場合は新しいメッセージに切り替え
        if len(current_message) + len(user_line) > 2000:
            message_chunks.append(current_message)
            current_message = base_message + user_line  # ベースメッセージを再利用
        else:
            current_message += user_line

    # 最後のメッセージを追加
    if current_message:
        message_chunks.append(current_message)
        
    # 最初のメッセージはresponseで
    await interaction.followup.send(message_chunks[0], ephemeral=True)

    # 2つ目以降はfollowupで送信
    for msg in message_chunks[1:]:
        await interaction.followup.send(msg, ephemeral=True)
