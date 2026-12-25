# Every Door JP Address

Every Door 7.1 で日本の住所を自由入力できるプラグインです。[OsmJpPostalMap](https://github.com/yui-Kitamura/OsmJpPostalMap) の階層入力と同じ12項目を、同じ順番で表示します。入力できる部分だけ記入してください。

**[jp_address.edp をダウンロード](https://raw.githubusercontent.com/yui-Kitamura/every-door-jp-address/main/jp_address.edp)**　·　バージョン 1.0　·　Plugin API 1.1

## インストール

1. Every Door を起動し、ダウンロードした `jp_address.edp` を「Every Door で開く」で読み込みます。
2. 「設定 → プラグイン」で「日本の住所入力」が有効か確認します。無効なら有効にします。
3. 施設モードで対象の施設を開きます。新規作成で試すなら種類の検索欄に **jpcafe** と入力し、「喫茶店 (jpcafe)」を選んでください。テストだけなら保存せず戻ります。

ファイルを開けないときは「設定 → プラグイン → ＋ → 右上のQRコード」から次のコードを読み取ってください。GitHub 上の同じファイルを取得します。

<img src="install.png" width="228" alt="Every Door 内で読み取るインストール用QRコード">

## 入力例

「〒409-3843 山梨県中央市西花輪4582-1」を入力する例です。番地と号を別々に入力します。

| 項目 | OSMキー | 入力例 |
| --- | --- | --- |
| 郵便番号 | `addr:postcode` | 409-3843 |
| 都道府県 | `addr:province` | 山梨県 |
| 郡 | `addr:county` | |
| 市区町村 | `addr:city` | 中央市 |
| 行政区 | `addr:suburb` | |
| 大字 | `addr:quarter` | |
| 丁目・町名・小字 | `addr:neighbourhood` | 西花輪 |
| 番地・街区符号 | `addr:block_number` | 4582 |
| 号・住居番号 | `addr:housenumber` | 1 |
| 建物名 | `addr:housename` | |
| 階 | `addr:floor` | |
| 部屋番号 | `addr:unit` | |

## 対応範囲と注意点

- 7.1 の配布APKから生成した795件のプリセットが対象です。検索例は郵便局 `jppostoffice`、郵便ポスト `jppostbox`、コンビニ `jpconvenience`、IT企業 `jpit`、建物全般 `jpbuilding` です。日本語検索から標準候補を選ぶと標準フォームになることがあります。
- 既存の施設はタグが一致するとプラグインのプリセットが優先されます。建物の簡易画面からは「さらに表示…」を開きます。住所だけのノード、未対応の種別、簡易画面自体には適用しません。
- 有効中は日本国外でも適用されます。種別名やアイコン、住所以外の欄の順序・折りたたみ方も変わります。元に戻すにはプラグインを無効にし、編集画面を開き直してください。
- 郵便番号は `000-0000` の入力例を表示します。7.1 のテキスト欄は前後の空白を除去します。形式チェック、全角数字の変換、住所候補の提示はありません。
- `addr:full` や `addr:street` の自動分割・削除は行いません。既存の住所と矛盾しないよう、保存前に右上のタグ一覧で確認してください。`addr:floor` は階の表記、`level` は地上階を0とする階数です。

## ビルドと検証

Python 3.10 以降の標準ライブラリだけで生成できます。[7.1 の公式APK](https://github.com/Zverik/every_door/releases/tag/v7.1) を用意して実行します。

```sh
python build.py everydoor-7.1.apk
python -m unittest -v
```

`build.py` は同梱DBのSHA-256を確認し、`dist/jp_address.edp` を生成します。テストでは配布版と生成結果の内容を比較します。仕様変更時は生成物をリポジトリ直下の配布版にも反映してください。

Android 13 エミュレータの Every Door 7.1 でインストール、喫茶店の新規作成、12項目の端末内保存と再表示を確認しました。実機と全種別の画面は未検証です。

## ライセンス

独自部分は [MIT](LICENSE) です。Every Door 7.1 と iD Tagging Schema に由来するプリセット情報については [NOTICE.txt](NOTICE.txt) を参照してください。
