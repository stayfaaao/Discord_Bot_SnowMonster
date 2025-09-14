import asyncio

# ユーザーのボタン回数管理のための導入
from datetime import datetime
from collections import defaultdict

from . import data_store

# ユーザーIDをキーとして、[アクション回数, 最後にアクションを行った日付]を記録する辞書
user_actions = defaultdict(lambda: [0, datetime.utcnow().date()])

ACTION_LIMIT = 20  # アクションの最大回数を設定


async def create_voice_channel(interaction, vc_name, room_number, limit_number):
    user_id = interaction.user.id
    today = datetime.utcnow().date()
    actions, last_action_date = user_actions[user_id]

    # ユーザーが最後にアクションを行った日が今日でなければ、カウンターをリセット
    if last_action_date != today:
        actions = 0
    # 今日のアクション回数を確認
    if actions > ACTION_LIMIT - 1:
        # アクション回数が上限に達している場合
        await interaction.followup.send(
            "今日のボタンを押す回数の上限に達しました。", ephemeral=True
        )
        # 作成申請があったけど作成されなかったVCのstatusを探す
        for rooms in data_store.rooms: 
            if rooms["room_number"] == room_number:
                # 部屋の状態をemptyに更新
                rooms["status"] = "empty"
                print(
                    f"Room {rooms['room_number']} reset to empty with original id {rooms['id']}"
                )
                break  # 更新後はループを抜ける

    else:
        user_actions[user_id] = [actions + 1, today]  # アクション回数をインクリメント
        # メッセージが送信されたチャンネルのカテゴリを取得
        category = interaction.channel.category

        # カテゴリ内にVCを作成
        # vc_name = "新しいVC"  # VCの名前
        vc = await category.create_voice_channel(vc_name)

        # 人数制限の設定
        if limit_number != 99: # 99が指定された場合は人数制限をかけない
            await vc.edit(user_limit=limit_number)

        # @everyone ロールに対する権限の設定（サンプル）
        # 実際にサーバーで使用する権限設定
        await vc.set_permissions(
            interaction.guild.default_role,
            connect=True,
            speak=True,
            stream=True,
            use_embedded_activities=True,  # これがユーザーアクティビティ許可
            use_soundboard=True,
            use_external_sounds=True,
            use_voice_activation=True,
            send_messages=True,
            embed_links=True,
            attach_files=True,
            add_reactions=True,
            use_external_emojis=True,
            use_external_stickers=True,
            send_tts_messages=True,
            use_application_commands=True,
        )

        # 部屋IDにユーザーIDを紐づけてるリストに追加
        data_store.room_user_mapping[vc.id] = user_id

        # 作成したVCがVC番号リストにあるならvc.idを紐づける。
        for rooms in data_store.rooms:
            # vc.nameが部屋のroom_numberと一致するかチェック
            if rooms["room_number"] == room_number:
                # 一致した場合、部屋のidをvc.idで更新
                rooms["id"] = vc.id
                print(f"Updated {vc_name} with id {vc.id}")
                break  # 更新後はループを抜ける

        max_checks = 6  # チェック回数を設定
        interval = 10  # チェックの秒数間隔を設定
        wait_time = max_checks * interval
        vcnullcount = 0
        for a in range(max_checks):
            await asyncio.sleep(interval)  # interval秒待機
            if vc and len(vc.members) == 0:  # VCの最新の状態を取得
                vcnullcount += 1
        if vcnullcount == max_checks:
            await vc.delete()
            print(f"{wait_time}経っても誰も入らなかったので{vc_name}を削除しました")
            await interaction.followup.send(
                f"{vc_name}に誰もいなかったため、削除されました！", ephemeral=True
            )
            del data_store.room_user_mapping[
                vc.id
            ]  # ここ非同期処理じゃないからawaitはいらない
            # 使用後の部屋の状態を空にする
            for a in rooms:
                # 指定されたidが部屋のidと一致するかチェック
                if rooms["id"] == vc.id:
                    # 部屋の状態をemptyに更新
                    rooms["status"] = "empty"
                    print(
                        f"Room {rooms['room_number']} reset to empty with original id {rooms['id']}"
                    )
                    break  # 更新後はループを抜ける
