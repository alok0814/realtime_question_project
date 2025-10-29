import cv2
import pyaudio
import wave
import time

# ステップ1で作成したシミュレーション関数を読み込む
from api_mock import call_qwen_api_mock 

# --- 音声録音の設定 ---
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
CHUNK = 1024
RECORD_SECONDS = 3
AUDIO_FILENAME = "temp_audio.wav" # .gitignoreで除外設定済み

# --- 映像（Webカメラ）の設定 ---
IMAGE_FILENAME = "temp_frame.jpg" # .gitignoreで除外設定済み

# 1. Webカメラを起動
cap = cv2.VideoCapture(0) # 0は内蔵カメラ
if not cap.isOpened():
    print("エラー: Webカメラを起動できませんでした。")
    exit()

print("Webカメラを起動しました。「s」キーを押すとAPIに送信します。「q」キーで終了します。")

# メインループ
while True:
    ret, frame = cap.read()
    if not ret:
        print("エラー: カメラからフレームを取得できませんでした。")
        break

    cv2.imshow("Webcam Feed - 's'で送信, 'q'で終了", frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break

    if key == ord('s'):
        print("\n====================")
        print("キー入力検知：処理を開始します...")

        # --- ステップ1：映像と音声をファイルに保存 ---

        # 映像を保存
        cv2.imwrite(IMAGE_FILENAME, frame)
        print(f"'{IMAGE_FILENAME}' を保存。")

        # 音声を録音
        try:
            audio = pyaudio.PyAudio()
            stream = audio.open(format=FORMAT, channels=CHANNELS,
                                rate=RATE, input=True,
                                frames_per_buffer=CHUNK)
            print("3秒間の音声を録音中...")
            frames = []
            for _ in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
                data = stream.read(CHUNK)
                frames.append(data)

            print("録音完了。")
            stream.stop_stream()
            stream.close()
            audio.terminate()

            wf = wave.open(AUDIO_FILENAME, 'wb')
            wf.setnchannels(CHANNELS)
            wf.setsampwidth(audio.get_sample_size(FORMAT))
            wf.setframerate(RATE)
            wf.writeframes(b''.join(frames))
            wf.close()
            print(f"'{AUDIO_FILENAME}' を保存。")

        except Exception as e:
            print(f"音声の録音中にエラーが発生しました: {e}")
            continue # エラーが起きてもループを続ける

        # --- ステップ2 & 3：API呼び出しと結果表示 ---

        print("APIに送信中...")

        # APIシミュレーション関数を呼び出す
        question = call_qwen_api_mock(IMAGE_FILENAME, AUDIO_FILENAME)

        # 結果を表示
        print("\n[AIからの質問]:")
        print(f"  >> {question}")
        print("====================")
        print("\n次の入力を待機中...")


# 終了処理
cap.release()
cv2.destroyAllWindows()
print("プログラムを終了しました。")