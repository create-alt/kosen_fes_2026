# 開発ガイド

[作品紹介](../README.md) ｜ [システム構成](architecture.md) ｜ [コマンド一覧](../Vision/COMMANDS.md)

## 実行位置

ルートの `main.py` と `realtime.py` は従来の起動方法を維持するための入口です。処理を変更するときは `Vision/` 内のファイルを編集してください。コマンドで指定する相対パスの基準は、端末の現在のフォルダです。

| 目的 | ルートから実行するコマンド |
| --- | --- |
| カメラで検出 | `python realtime.py` |
| 手元の動画で検出 | `python main.py bag.mp4 --save-video` |
| 骨格推定の検証 | `python Vision/validation.py bag.mp4` |
| バッグの教師データ作成 | `python Vision/collect_dataset.py bag.mp4` |
| 別名で学習結果を保存 | `python Vision/train_yolo.py --out Vision/models/bag_custom.pt` |

動画は別途用意してください。Unity側の起動は [UnitySide](../UnitySide/README.md)、ダミー入力による確認は [tools](../tools/README.md) を参照してください。

## モデルと出力先

- 検出には `Vision/models/bag_yolo.pt` と `Vision/models/yolo11n-pose.pt` を使います。独自の骨格モデルを `Vision/models/pose_model.pt` に置くと、そちらが優先されます。
- バッグの学習元は `Vision/models/yolo11n-seg.pt` です。学習時に `--out` を省略すると既定のバッグモデルを上書きします。
- 既存のコマンドでモデルを明示している場合は、新しいパスに変更してください。例として、ルートからは `--yolo-weights Vision/models/bag_yolo.pt` を指定します。
- 教師データと学習結果の既定の保存先は `Vision/dataset/` と `Vision/runs/` です。以前の学習結果を参照する場合は、ルートの `runs/` と区別してください。

ビルド済みのゲーム、学習ログ、一時プロジェクトはGit管理の対象外です。新しく取得した環境では `UnitySide/` をUnity Hubで開いてください。
