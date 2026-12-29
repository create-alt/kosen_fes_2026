# カメラからリングまで

[作品紹介に戻る](../README.md)

```mermaid
flowchart TD
    A[カメラ映像] --> B[YOLO Segmentation：バッグの輪郭と傾き]
    A --> C[YOLO Pose：頭・肩・腰・手首]
    B --> D[左右の手とバッグの接触を判定]
    C --> D
    C --> E[基準姿勢からの移動を推定]
    D --> F[Python：操作データをJSONに変換]
    E --> F
    F -->|UDP 5005| G[Unity：攻撃と移動を反映]
```

## 連打と接触を区別する

[vision.py](../Vision/vision.py) でバッグと人を並列に検出し、[logic.py](../Vision/logic.py) で手首を中心とした円とバッグの輪郭を比較します。手が触れ続けている間は同じ一打として扱い、同じ手の次のパンチまで既定で0.5秒の間隔を取ります。左右の手は別々に管理します。

軽く触れた場合と打ち込んだ場合を区別したいときは、例えば `--threshold 8` で、接触に加えてバッグが基準から8度以上傾くことを条件にできます。

## 体の動きを伝える

画面内の頭の高さ、バッグに対する体の位置、肩から腰までの見かけの長さを使います。しゃがんだり前かがみになったりすると、胴の見かけの長さも変わるため、奥行きの推定には誤差が生じます。

[output.py](../Vision/output.py) が毎フレーム送るデータの例です。

```json
{
    "forward": 0.5,
    "head": 0.667,
    "depth": 0.0,
    "feet": 0.0,
    "punch": 1
}
```

`forward` は前後位置、`head` は頭の高さ、`depth` は左右移動に使う奥行きです。`feet` は0固定で、`punch` は打った瞬間の1フレームだけ1になります。UDPではこのパケットが失われると一打が伝わらないことがあります。

Unity側では [UdpTrackingInput.cs](../UnitySide/Assets/Scripts/UdpTrackingInput.cs) が受信し、[PlayerController.cs](../UnitySide/Assets/Scripts/PlayerController.cs) が移動と攻撃に反映します。各値の範囲や未検出時の扱いは [画像処理の仕様](../Vision/README.md) にまとめています。
