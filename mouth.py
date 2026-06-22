import os
import torch
import io
import pygame


def download_silero_tts():
    local_file = 'model.pt'
    if not os.path.isfile(local_file):
        torch.hub.download_url_to_file('https://models.silero.ai/models/tts/ru/v5_5_ru.pt',
                                       local_file)
        return "installed"
    return "already installed"


def speak(text):
    device = torch.device('cpu')
    torch.set_num_threads(2)
    local_file = 'model.pt'
    buffer = io.BytesIO()
    model = torch.package.PackageImporter(local_file).load_pickle("tts_models", "model")
    model.to(device)

    # example_text = 'Меня Б+ИМО зовут. Кстати я круче яндекс эй ай, ЖОПА'
    sample_rate = 24000
    speaker = 'baya'

    audio_paths = model.save_wav(text=text,
                                 speaker=speaker,
                                 sample_rate=sample_rate,
                                 audio_path=buffer
                                 )

    buffer.seek(0)

    return buffer


# pygame.init()
# pygame.mixer.init(frequency=24000, size=-16, channels=1)
# screen = pygame.display.set_mode((400, 300))
# pygame.display.set_caption("Silero TTS Integration")
# running = True
#
#
# # audio_test = pygame.mixer.Sound(a)
#
# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#
#         elif event.type == pygame.KEYDOWN:
#             if event.key == pygame.K_SPACE:
#                 audio_test = pygame.mixer.Sound(speak("Эй пошёл нахуй гыгыгыгы"))
#                 audio_test.play()
#
# pygame.quit()
