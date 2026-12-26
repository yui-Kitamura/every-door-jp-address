# Every Door JP Address

Every Door で日本の住所を自由入力できるプラグインです。[OsmJpPostalMap](https://github.com/yui-Kitamura/OsmJpPostalMap) の階層入力と同じ12項目を、同じ順番で表示します。入力できる部分だけ記入してください。

**Android で地物の種類を日本語で検索するには、[Every Door β を推奨します](https://github.com/yui-Kitamura/every_door/releases/tag/beta-map-refresh-b173e7a)。** 「カフェ」「喫茶店」「珈琲」のどれで検索しても「喫茶店 (jpcafe)」を選べます。

[Every Door β の APK をダウンロード](https://github.com/yui-Kitamura/every_door/releases/download/beta-map-refresh-b173e7a/EveryDoor-beta-map-refresh.apk)（Android 用・非公式の検証版）

この β 版は [PR #1076](https://github.com/Zverik/every_door/pull/1076) の日本語検索に、保存後の地図更新の修正を加えたものです。旧β版をお使いの方は、アンインストールせずに上書きインストールしてください。プラグインの再導入は不要です。公式版と併用できます。別アプリなので、公式版に導入済みの方も β 版でプラグインをインストールしてください。

**[jp_address.edp をダウンロード](https://raw.githubusercontent.com/yui-Kitamura/every-door-jp-address/main/jp_address.edp)**　·　バージョン 1.0　·　Plugin API 1.1

## インストール

1. Every Door β を起動し、表示言語が日本語になっていることを確認します。
2. ダウンロードした `jp_address.edp` を Every Door β で開きます。ファイルを開けない場合は、アプリの「設定 → プラグイン → ＋ → 右上のQRコード」から下のコードを読み取ってください。
3. 「設定 → プラグイン」で「日本の住所入力」を有効にします。

<img src="install.png" width="228" alt="日本の住所入力プラグインのインストール用QRコード">

## 日本語検索を試す

施設モードで「＋」を押し、位置を決めてから種類の検索欄に「カフェ」と入力します。候補から **喫茶店 (jpcafe)** を選ぶと、住所の入力欄が12項目表示されます。動作確認だけなら保存せずに戻ってください。

**公式版 7.1 でも使えます。** 上の手順で公式版を使い、種類の検索欄に `jpcafe` と入力してください。日本語で検索すると標準の候補が表示され、プラグインの住所欄が出ないことがあります。

### β 版でカップのボタンが2つ表示される場合

β 版に同梱の `Plugin Under Construction` が有効だと、カップのボタンが重複し、公衆電話などを扱うマイクロマッピングモードが表示されなくなることがあります。

「設定 → プラグイン → Plugin Under Construction」で **Enable をオフにするか、Delete で削除** することをおすすめします。「日本の住所入力」は有効のままにしてください。再起動後に症状が戻った場合は、同じ設定を再確認してください。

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

- 7.1 の配布APKから生成した795件のプリセットが対象です。検索例は郵便局 `jppostoffice`、郵便ポスト `jppostbox`、コンビニ `jpconvenience`、IT企業 `jpit`、建物全般 `jpbuilding` です。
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

Android 13 エミュレータの Every Door 7.1 でインストール、喫茶店の新規作成、12項目の端末内保存と再表示を確認しました。同じエミュレータで Every Door β（723ce8c）の「カフェ」「喫茶店」「珈琲」での検索と、喫茶店の住所欄12項目の表示を確認しました。修正版（b173e7a）では、既存建物の保存直後に地図と簡易画面に住居番号が反映され、詳細を開き直しても12項目が保持されることを確認しました。全種別の画面は未検証です。

## ライセンス

独自部分は [MIT](LICENSE) です。Every Door 7.1 と iD Tagging Schema に由来するプリセット情報については [NOTICE.txt](NOTICE.txt) を参照してください。
