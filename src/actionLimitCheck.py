# ユーザーのボタン回数管理のための導入
from datetime import datetime
from collections import defaultdict

# ユーザーIDをキーとして、[アクション回数, 最後にアクションを行った日付]を記録する辞書
user_actions = defaultdict(lambda: [0, datetime.utcnow().date()])

ACTION_LIMIT = 100  # アクションの最大回数を設定

async def limitCheck(interaction):
    # ユーザーが最後にアクションを行った日が今日でなければ、カウンターをリセット
    user_id = interaction.user.id
    today = datetime.utcnow().date()
    actions, last_action_date = user_actions[user_id]
    if last_action_date != today:
        actions = 0
    # 今日のアクション回数を確認
    if actions > ACTION_LIMIT - 1:
        # アクション回数が上限に達している場合
        await interaction.response.send_message( f"<@{user_id}>はボタンを本日{ACTION_LIMIT}回以上押しています。押しすぎです。")
        print(f"ユーザー{interaction.user.name}が今日のボタンを押す回数の上限に達しました。")
        return False  # アクション回数が上限に達している
    
    user_actions[user_id] = [actions + 1, today]  # アクション回数をインクリメント
    return True  # アクション回数が上限に達していない
    