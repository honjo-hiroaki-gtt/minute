# SSMLからテスト用音声ファイルを作成する手順

Azure Speech Service の Text-to-Speech API を使用して、SSMLファイルからWAV音声ファイルを生成する方法を説明します。

## 前提条件

- Azure Speech Service のサブスクリプションキー
- Azure Speech Service のリージョン（例: `japaneast`）
- curl コマンド

## 手順

### 1. SSMLファイルを作成

`.data/meeting.ssml` などにSSMLファイルを作成します。

```xml
<speak version="1.0"
       xmlns="http://www.w3.org/2001/10/synthesis"
       xmlns:mstts="http://www.w3.org/2001/mstts"
       xml:lang="ja-JP">

  <voice name="ja-JP-KeitaNeural">
    こんにちは。テストです。
  </voice>

</speak>
```

#### SSMLの注意点

- `<break>` タグは必ず `<voice>` タグの内側に配置すること
- 使用可能な日本語音声:
  - `ja-JP-KeitaNeural` (男性)
  - `ja-JP-NanamiNeural` (女性)
  - `ja-JP-DaichiNeural` (男性)
  - `ja-JP-ShioriNeural` (女性)

### 2. 環境変数を設定

`.env` ファイルから読み込むか、直接指定します。

```bash
# .envファイルがある場合（パースエラーが出る場合は直接指定）
export AZURE_SPEECH_KEY="your-subscription-key"
export AZURE_SPEECH_REGION="japaneast"
```

### 3. curlコマンドでWAVファイルを生成

```bash
curl -X POST \
  "https://${AZURE_SPEECH_REGION}.tts.speech.microsoft.com/cognitiveservices/v1" \
  -H "Ocp-Apim-Subscription-Key: ${AZURE_SPEECH_KEY}" \
  -H "Content-Type: application/ssml+xml" \
  -H "X-Microsoft-OutputFormat: riff-24khz-16bit-mono-pcm" \
  -d @.data/meeting.ssml \
  -o .data/meeting.wav
```

### 4. 確認

```bash
ls -la .data/meeting.wav
```

ファイルサイズが0でなければ成功です。

## トラブルシューティング

### HTTP 400 エラー

SSMLの形式に問題があります。よくある原因:
- `<break>` タグが `<voice>` タグの外にある
- XMLの構文エラー

### HTTP 401 エラー

APIキーが無効です。キーを確認してください。

### HTTP 403 エラー

リージョンとキーの組み合わせが正しくありません。

### ファイルサイズが0

エラーレスポンスを確認するため、`-v` オプションを追加して実行:

```bash
curl -v -X POST \
  "https://${AZURE_SPEECH_REGION}.tts.speech.microsoft.com/cognitiveservices/v1" \
  -H "Ocp-Apim-Subscription-Key: ${AZURE_SPEECH_KEY}" \
  -H "Content-Type: application/ssml+xml" \
  -H "X-Microsoft-OutputFormat: riff-24khz-16bit-mono-pcm" \
  -d @.data/meeting.ssml \
  -o .data/meeting.wav \
  -w "\nHTTP Status: %{http_code}\n"
```

## 参考リンク

- [Azure Speech Service Text-to-Speech REST API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/rest-text-to-speech)
- [SSML リファレンス](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup)
- [サポートされている音声一覧](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)
