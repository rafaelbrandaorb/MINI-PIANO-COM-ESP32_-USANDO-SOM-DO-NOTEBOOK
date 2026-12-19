import time
import winsound
import serial

PORT = "COM5"    # Troque pela porta COM do seu ESP32
BAUD = 115200

# Trecho inicial de "Asa Branca" (frequencia em Hz, duracao em ms)
ASA_BRANCA = [
    (262, 260), (294, 260), (330, 420), (392, 420), (392, 320), (330, 500),
    (349, 260), (349, 460), (294, 260), (294, 460),
    (262, 260), (294, 260), (330, 340), (392, 340), (330, 340), (294, 600),
]

def tocar_asa_branca():
    for freq, ms in ASA_BRANCA:
        winsound.Beep(freq, ms)
        time.sleep(0.04)

def main():
    print("1 = tocar Asa Branca agora | Enter = modo 6 botoes pela Serial")
    escolha = input("> ").strip()
    if escolha == "1":
        tocar_asa_branca()
        return

    with serial.Serial(PORT, BAUD, timeout=0.05) as ser:
        print(f"Ouvindo {PORT} em {BAUD}... (Ctrl+C para sair)")
        while True:
            linha = ser.readline().decode(errors="ignore").strip()
            if linha.startswith("NOTE:"):
                freq = int(linha.split(":")[1])
                winsound.Beep(freq, 180)

if __name__ == "__main__":
    main()
