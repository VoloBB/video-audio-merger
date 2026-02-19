import os
import warnings
from moviepy import VideoFileClip, AudioFileClip

# Ігноруємо технічний спам у терміналі
warnings.filterwarnings("ignore")

video_file = "red_cross_v4.mp4"
audio_file = "ria_13016_Червоний Хрест_02 26.mp3"
output_file = "Ukraine_Safety_Final_Fixed.mp4"

def main():
    if not os.path.exists(video_file) or not os.path.exists(audio_file):
        print("Помилка: Файли не знайдено!")
        return

    print("Починаю фінальне зведення (ігноруючи попередження)...")
    
    # logger=None прибере зайвий спам з прогрес-бару, якщо він заважає
    video = VideoFileClip(video_file)
    audio = AudioFileClip(audio_file)

    # Примусово обрізаємо відео під звук і накладаємо доріжку
    # Спосіб logger=None допоможе скрипту не зависати на звітах про помилки
    final_video = video.with_duration(audio.duration).with_audio(audio)

    # Записуємо. Параметр threaded=True може прискорити процес на твоїй системі
    final_video.write_videofile(
        output_file, 
        codec="libx264", 
        audio_codec="aac", 
        audio_bitrate="320k",
        logger=None 
    )
    
    video.close()
    audio.close()
    
    print(f"Успіх! Файл готовий: {output_file}")

if __name__ == "__main__":
    main()