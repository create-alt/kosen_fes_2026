# UDP通信の確認

[作品紹介](../README.md) ｜ [通信仕様](../docs/architecture.md)

リポジトリのルートから実行します。送信側では [画像処理環境](../Vision/README.md) のOpenCVとNumPyを使います。カメラやモデルの読み込みは不要です。

1. Unityの代わりに受信を確認する場合はUnityの再生を止め、端末で `python tools/recv_check.py --port 5005 --timeout 15` を実行します。
2. 15秒以内に別の端末で `python tools/send_dummy.py --udp 127.0.0.1:5005 --seconds 5` を実行します。
3. 受信側で前後位置と頭の高さが変化し、約1秒ごとに `punch=1` と表示されることを確認します。

ゲームで試す場合は、受信ツールを終了してからUnityを再生し、送信側だけ実行します。別PCの場合は送信先を受信側のIPアドレスに置き換えます。

`legacy/` は旧 `unity_test/` の確認用です。旧版の受信側は `head`、`body`、`hit` を参照するため、同じフォルダの送信側と組み合わせて全項目形式で使います。
