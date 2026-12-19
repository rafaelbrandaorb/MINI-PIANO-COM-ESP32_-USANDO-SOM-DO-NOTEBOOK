# 🎹 Mini Piano com ESP32 (6 Botões + Áudio no Notebook)

Este projeto é uma adaptação de um mini piano clássico com Arduino (8 botões + buzzer) para quem está com menos componentes na bancada: usa apenas um **ESP32**, **6 botões (*push buttons*)** e reproduz o áudio diretamente nos alto-falantes do **notebook (Windows)** via comunicação Serial + Python.

Inclusive, conta com um modo automático para tocar o trecho inicial de **Asa Branca**.

---

## 🛠️ Materiais Necessários

* 1x Placa **ESP32** (ex.: ESP32 Dev Module)
* 6x Botões (*push buttons*)
* 1x Protoboard e jumpers
* 1x Cabo USB de **dados**
* Notebook com **Windows** e **Python 3** instalado

---

## 🔌 Esquema de Ligação

Como o código utiliza o `INPUT_PULLUP` interno do ESP32, **não é necessário usar resistores externos**. Basta ligar um lado de cada botão ao barramento `GND` comum e o outro lado ao pino GPIO correspondente:

| Botão | Nota | Frequência | Pino ESP32 | Outro terminal |
| :--- | :--- | :--- | :--- | :--- |
| Botão 1 | Dó (`C4`) | `262 Hz` | **GPIO 4** | **GND** |
| Botão 2 | Ré (`D4`) | `294 Hz` | **GPIO 16** | **GND** |
| Botão 3 | Mi (`E4`) | `330 Hz` | **GPIO 17** | **GND** |
| Botão 4 | Fá (`F4`) | `349 Hz` | **GPIO 18** | **GND** |
| Botão 5 | Sol (`G4`) | `392 Hz` | **GPIO 19** | **GND** |
| Botão 6 | Lá (`A4`) | `440 Hz` | **GPIO 21** | **GND** |

> **Dica:** Se algum botão não responder, gire-o 90° ou ligue os fios nos terminais diagonais do *push button*.

---

## 🚀 Como Executar

### 1. Gravar o código no ESP32

1. Abra o arquivo `esp32_piano_serial.ino` na **Arduino IDE**.
2. Em **Ferramentas > Placa**, selecione o modelo do seu ESP32.
3. Em **Ferramentas > Porta**, selecione a porta `COM` correta.
4. Faça o **Upload** do código.
5. Teste abrindo o **Monitor Serial** em **`115200 baud`**: ao apertar os botões, deve aparecer `NOTE:262` (até `NOTE:440`) e `STOP` ao soltar.
6. **Feche o Monitor Serial** antes de rodar o Python para não bloquear a porta `COM`.

### 2. Rodar o player em Python no Windows

No terminal (Prompt de Comando ou PowerShell), instale a biblioteca `pyserial`:

```bash
pip install pyserial
```

Abra o arquivo `piano_asa_branca.py`, altere a variável `PORT = "COM3"` para a porta do seu ESP32 e execute:

```bash
python piano_asa_branca.py
```

* Digite **`1` + Enter** para ouvir o trecho de **Asa Branca** automático.
* Apenas pressione **Enter** para tocar livremente usando os 6 botões físicos.

---

## 📝 Limitação da Melodia (6 Botões)

A melodia original de *Asa Branca* em Dó maior utiliza notas acima de Lá (como **Si - 494 Hz** e **Dó5 - 523 Hz**). Com apenas 6 teclas físicas, o código traz uma adaptação do trecho inicial. Caso queira alcançar as notas mais agudas sem adicionar hardware, uma boa evolução é transformar o **Botão 6 (`GPIO 21`)** em um botão *shift* de oitava no código do ESP32.

---

## 📁 Estrutura do Repositório

```text
├── esp32_piano_serial.ino   # Código para gravar no ESP32
├── piano_asa_branca.py      # Script Python para tocar áudio no Windows
└── README.md                # Documentação do projeto
```