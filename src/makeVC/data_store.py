# 作成した部屋のIDとユーザーIDを保存するための辞書
room_user_mapping = {"room_id": "user_id"}

# VCが空になった時刻を記録する辞書
empty_vc_timestamps = {"channel_id": "time"}

# 作成した部屋が何番目に作成されたかを記録する

# VC1からVC99までの部屋を準備し、各部屋にはstatusとidが含まれる
# 今回は名前が結構変わるので、それに対応させる必要がある。
rooms = [
    {
        "room_number": int(room_number),
        "status": "empty",
        "id": room_number
    }
    for room_number in range(1, 100)
]