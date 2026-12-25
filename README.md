# Every Door JP Address

[Every Door](https://every-door.app/) で、OpenStreetMap の住所タグを日本の住所順に入力できるようにするプラグインです。

**現在は設計段階です。** まだインストールできる配布版はありません。

## 初版の方針

Every Door 7.1 を対象に、[OsmJpPostalMap](https://github.com/yui-Kitamura/OsmJpPostalMap) と項目名や並び順をそろえた自由入力欄を検討しています。

たとえば「山梨県中央市西花輪4582-1」は、次のように分けて入力する想定です。

| 項目 | 入力例 | OSM タグ |
| --- | --- | --- |
| 都道府県 | 山梨県 | `addr:province` |
| 市区町村 | 中央市 | `addr:city` |
| 丁目・町名・小字 | 西花輪 | `addr:neighbourhood` |
| 番地・街区符号 | 4582 | `addr:block_number` |
| 号・住居番号 | 1 | `addr:housenumber` |

## ライセンス

[MIT License](LICENSE)
