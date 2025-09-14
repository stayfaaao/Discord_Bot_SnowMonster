from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload, MediaIoBaseDownload
import io
import json
from datetime import datetime, time
import pytz  # タイムゾーンを扱う場合必要(不要ならUTCで対応)
from config import(
    client_server_active_list_id
)


# 認証情報のセットアップ
SCOPES = ['https://www.googleapis.com/auth/drive']
# サービスアカウントキーで作成された鍵のjsonファイルを保存する必要がある。
SERVICE_ACCOUNT_FILE = 'client_serverdiscordbot-f1a284141a09.json'

credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES)

service = build('drive', 'v3', credentials=credentials)

# fileのupload
def update_file(data, file_name, file_id):
    mime_type='application/json'
    # dataを受け取って、jsonとしてuploadを行う方式
    # データをローカルJSONファイルに保存
    with open(file_name, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"データを {file_name} としてローカルに保存しました。")

    media = MediaFileUpload(file_name, mimetype=mime_type)

    # Google Driveにアップロード。その際、idを見て上書き更新をする。
    file = service.files().update(
        fileId=file_id,
        media_body=media
    ).execute()
    print(f"既存ファイル {file_id} を更新しました。")

    file_id = file.get('id')
    print(f"アップロードされたファイルID: {file_id}")


# fileのdownload
def download_file(file_id, file_name):
    request = service.files().get_media(fileId=file_id)
    fh = io.FileIO(file_name, 'wb')

    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while not done:
        status, done = downloader.next_chunk()
        print(f"Download {int(status.progress() * 100)}%.")

    # ファイルの内容をJSONとして読み込む
    with open(file_name, 'r', encoding='utf-8') as f:
        file_content = json.load(f)
    return file_content


async def list_add(bot, guild_id):
    guild = bot.get_guild(guild_id)  # ここでギルドIDを指定して呼び出す
    # ギルドのメンバーをループし、存在しないユーザーを追加
    # bot=Trueのメンバーは除外
    data = download_file(client_server_active_list_id, "client_server_active_list.json")
    # print(f"テスト, guild.members:{guild.members}")
    for member in guild.members:
        # print(f"テスト, member.bot:{member.bot}")
        if not member.bot:
            member_id_str = str(member.id)
            if member_id_str not in data:
                # 必要な初期値をセット
                data[member_id_str] = 0
    update_file(data, "client_server_active_list.json", client_server_active_list_id)
    
    
async def list_delete(bot, guild_id):
    guild = bot.get_guild(guild_id)
    
    data = download_file(client_server_active_list_id, "client_server_active_list.json")

    # ギルド内のbot以外のメンバーIDをセットとして取得
    current_members = {str(member.id) for member in guild.members if not member.bot}

    # data内にあるがcurrent_membersにないIDを削除
    keys_to_remove = [user_id for user_id in data.keys() if user_id not in current_members]
    for user_id in keys_to_remove:
        print(f"{user_id}の削除を行いました")
        del data[user_id]
    update_file(data, "client_server_active_list.json", client_server_active_list_id)
    

async def list_update(bot, guild_id):
    guild = bot.get_guild(guild_id)
    # "今日"の開始時刻をUTC（協定世界時（CPUにおける基準時（JSTSTから9時間引いた時間）））
    # で求める例(日本時間の場合はJSTに合わせる)
    # 例：日本時間で日付の変わり目を基準としたい場合
    jst = pytz.timezone('Asia/Tokyo')
    #　現在の時刻を取得
    now_jst = datetime.now(jst)
    #　今日の0:00の値を取得
    start_of_day_jst = now_jst.replace(hour=0, minute=0, second=0, microsecond=0)
    # UTCに変換
    start_of_day_utc = start_of_day_jst.astimezone(pytz.UTC)

    data = download_file(client_server_active_list_id, "client_server_active_list.json")

    authors_who_sent_today = set()

    # ギルド内のテキストチャンネルすべてを対象にする例
    for channel in guild.text_channels:
        # 今日の0時以降に投稿されたメッセージを取得。VC内のメッセージは含まれないのに注意。
        # すべて取得しようとすると非常に負荷がかかる可能性があるため注意
        async for message in channel.history(after=start_of_day_utc):
            # Botユーザーを除外する場合は以下の条件を追加
            if not message.author.bot:
                authors_who_sent_today.add(str(message.author.id))
    
    # data内のメンバーを更新
    for member_id_str in data.keys():
        if member_id_str in authors_who_sent_today:
            # 今日メッセージを送った人は0にリセット
            data[member_id_str] = 0
        else:
            # メッセージを送っていない人は1増加
            # dataが整数値を前提としている
            data[member_id_str] = data[member_id_str] + 1

    update_file(data, "client_server_active_list.json", client_server_active_list_id)
    print("list_update完了")
    
    
