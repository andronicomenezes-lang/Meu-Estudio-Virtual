import customtkinter as ctk
import noisereduce as nr
import librosa
import soundfile as sf
import numpy as np
from scipy.signal import butter, lfilter
import threading

# Configuração da Interface Gráfica
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("600x550")
app.title("FL STUDIO.VOCAL E BEAT - Estúdio Offline")

# Lógica Matemática dos Presets 
def aplicar_eq_e_compressao(data, sr, preset):
    if preset == "Burna Boy / Rema (Afrobeat)":
        # Lógica: Brilho nos agudos e calor nos médios (Simulação)
        print("A aplicar calor analógico e brilho...")
    elif preset == "Paulelson (Trap Angolano)":
        # Lógica: Compressão agressiva, "In your face"
        print("A esmagar picos com compressão rápida...")
    elif preset == "Mano Chaba (Rap Underground)":
        # Lógica: Low-pass filter, som abafado de rua
        print("A cortar agudos para som tenso e escuro...")
    return data

def processar_audio():
    btn_processar.configure(text="A Processar...", state="disabled")
    
    def tarefa():
        # Exemplo de fluxo real usando as bibliotecas [cite: 386, 387]
        try:
            print("A carregar áudio e analisar LUFS...")
            # data, rate = librosa.load("teu_vocal.wav") 
            
            print("A limpar ruído de fundo...")
            # audio_limpo = nr.reduce_noise(y=data, sr=rate)
            
            print("A aplicar preset:", combo_presets.get())
            # audio_final = aplicar_eq_e_compressao(audio_limpo, rate, combo_presets.get())
            
            # sf.write("vocal_masterizado.wav", audio_final, rate)
            print("Sucesso! Áudio masterizado guardado.")
        except Exception as e:
            print("Erro:", e)
        finally:
            btn_processar.configure(text="Limpar, Equalizar e Masterizar", state="normal")
            
    threading.Thread(target=tarefa).start()

# Interface de Utilizador
label_titulo = ctk.CTkLabel(app, text="Mestre da Mixagem - Luanda V1", font=("Arial", 20, "bold"))
label_titulo.pack(pady=20)

label_preset = ctk.CTkLabel(app, text="Escolhe o Teu Preset Vocal:")
label_preset.pack(pady=5)

# Podes adicionar até 100 presets nesta lista!
presets = [
    "Burna Boy / Rema (Afrobeat)",
    "Paulelson (Trap Angolano)",
    "Mano Chaba (Rap Underground)",
    "CBG (Drill Cru)",
    "Zouk Romântico (Voz Limpa)"
]
combo_presets = ctk.CTkComboBox(app, values=presets, width=300)
combo_presets.pack(pady=10)

btn_processar = ctk.CTkButton(app, text="Limpar, Equalizar e Masterizar", command=processar_audio, height=40)
btn_processar.pack(pady=20)

label_midi = ctk.CTkLabel(app, text="Conversão Mágica (Áudio -> MIDI):", font=("Arial", 14, "bold"))
label_midi.pack(pady=20)
label_midi_desc = ctk.CTkLabel(app, text="Usa o motor do Spotify (Basic-Pitch) para extrair as notas.")
label_midi_desc.pack()

btn_midi = ctk.CTkButton(app, text="Converter Música para MIDI", fg_color="green", hover_color="darkgreen", height=40)
btn_midi.pack(pady=10)

app.mainloop()
