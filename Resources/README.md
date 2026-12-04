# 🏁 ESPeed Duel
### A Two-Player Reaction Game over CAN Bus

**Manalo, Guian Jaundell R.**

ESPeed Duel is a two-player reaction time game built on two ESP32 boards that talk to each other over a CAN bus. The **transmitter** holds the two player buttons, five LEDs, and a passive buzzer. The **receiver** runs the game logic, measures each reaction time, and shows the instructions, results, and score on a 1.3" OLED display.

The game works like an F1 race start. All five LEDs turn on, then go off one by one with a short beep each. After a random dark delay, all five LEDs light up together with a different, higher beep. That is the GO signal. The first player to press their button wins the point, and pressing too early gives the point to the opponent. First to 3 points wins the match.

The project combines three course topics in one system: **CAN communication** (two MCP2515 modules), **I2C communication** (the OLED display), and **digital/analog pins** (buttons, LEDs, buzzer, and the difficulty potentiometer).

---

## ✨ Features

| Feature | Description |
|---|---|
| **CAN Bus Link** | Two ESP32 boards exchange button presses, LED patterns, and sound events through MCP2515 CAN modules at 500 kbps |
| **F1-Style Start Lights** | Five LEDs turn off one by one, then all turn on together as the GO signal |
| **Audio Cues** | Short 1000 Hz beep every time an LED turns off, long 2500 Hz beep at GO (passive buzzer) |
| **Fair Reaction Timing** | Time is measured on the receiver only (GO sent → press received), so no clock sync between boards is needed |
| **False Start Detection** | Pressing before GO gives the point to the opponent (presses in the first 400 ms of a round are ignored) |
| **Adjustable Difficulty** | A potentiometer sets the longest random wait (1.5 s to 5 s) and shows EASY / MEDIUM / HARD only while it is being turned |
| **OLED Display** | Shows instructions, winner, reaction time in ms, and score on a 128×64 screen |
| **Score Tracking** | First player to 3 points wins the match, then scores reset |
| **No-Press Timeout** | If nobody presses within 3 s of GO, the round ends with no point |
| **Debounced Buttons** | 30 ms debounce on player buttons so a bounce is never read as a press |
| **Non-Blocking Code** | Both boards run on `millis()` timers and a game state machine, with no long `delay()` in the game loop |

---

## 🔩 Hardware Components

| Qty | Component |
|---|---|
| 2 | ESP32 development board |
| 2 | MCP2515 CAN bus module |
| 1 | 1.3" I2C OLED display (SH1106, 128×64) |
| 3 | Push button (Player 1, Player 2, Start) |
| 5 | LED |
| 5 | 220 Ω resistor |
| 1 | Passive buzzer |
| 1 | Potentiometer |
| 2 | USB cable or 5V DC power supply |
| — | Breadboard and jumper wires |

> The buzzer must be a **passive** buzzer. An active buzzer ignores the pitch, so the two sounds would not be different.

### Pin Configuration

**Transmitter (ESP32 #1)**

| Component | ESP32 Pin |
|---|---|
| Player 1 button | GPIO 32 (other leg to GND) |
| Player 2 button | GPIO 33 (other leg to GND) |
| LED 1 – LED 5 | GPIO 13, 14, 27, 26, 25 (each through a 220 Ω resistor to GND) |
| Passive buzzer | GPIO 4 (+), GND (−) |

**Receiver (ESP32 #2)**

| Component | ESP32 Pin |
|---|---|
| Start button | GPIO 32 (other leg to GND) |
| Potentiometer (signal) | GPIO 34 (outer pins to 3.3V and GND) |
| OLED SDA | GPIO 21 |
| OLED SCL | GPIO 22 |

**MCP2515 CAN module (both boards)**

| MCP2515 | ESP32 Pin |
|---|---|
| VCC | VIN (5V) |
| GND | GND |
| CS | GPIO 5 |
| SCK | GPIO 18 |
| SO (MISO) | GPIO 19 |
| SI (MOSI) | GPIO 23 |
| INT | Not connected (the code polls the module) |

**CAN bus between the two boards**

- CANH to CANH
- CANL to CANL

---

## 🗂️ Project Structure

```
ESPeed_Duel/
├── receiver/
│   └── receiver.ino
├── transmitter/
│   └── transmitter.ino
└── README.md
```

Each sketch is in its own folder with the same name as the `.ino` file, as the Arduino IDE requires.

---

## ⚙️ Requirements

### Software

- **Arduino IDE** with **ESP32 board support** 

### Arduino Libraries

| Library | Used for |
|---|---|
| `mcp2515` (arduino-mcp2515 by autowp) | CAN communication |
| `U8g2` (by olikraus) | OLED display (receiver only) |
| `SPI.h`, `Wire.h` | Built into the ESP32 core |

---

## 🔧 Configuration

### CAN module crystal (both sketches)

```cpp
#define MCP_CLOCK  MCP_8MHZ     // change to MCP_16MHZ if your crystal says 16.000
```

This value must be the **same on both boards** and must match the crystal printed on your MCP2515 module. Most blue modules use 8 MHz.

### OLED type (`receiver.ino`)

```cpp
U8G2_SH1106_128X64_NONAME_F_HW_I2C u8g2(U8G2_R0, U8X8_PIN_NONE);   // most 1.3" OLEDs
// U8G2_SSD1306_128X64_NONAME_F_HW_I2C u8g2(U8G2_R0, U8X8_PIN_NONE);  // if yours is SSD1306
```

### Game settings (`receiver.ino`)

| Constant | Value | Purpose |
|---|---|---|
| `STEP_MS` | 700 | Time between each LED turning off |
| `MIN_DARK_MS` | 500 | Shortest random dark wait after the last LED turns off |
| `WAIT_EASY` | 1500 | Longest random wait at the EASY end of the potentiometer |
| `WAIT_HARD` | 5000 | Longest random wait at the HARD end of the potentiometer |
| `GRACE_MS` | 400 | Presses in the first 400 ms of a round are ignored |
| `GO_TIMEOUT` | 3000 | Round ends with no point if nobody presses after GO |
| `RESULT_MS` | 4000 | How long the result stays on screen |
| `WIN_SCORE` | 3 | Points needed to win a match |
| `LEVEL_SHOW_MS` | 2000 | How long the level stays visible after the potentiometer stops moving |

### Sound settings (`transmitter.ino`)

| Constant | Value | Purpose |
|---|---|---|
| `STEP_FREQ` / `STEP_MS` | 1000 Hz / 150 ms | Short beep when an LED turns off |
| `GO_FREQ` / `GO_MS` | 2500 Hz / 600 ms | Long, higher beep at GO |

---

## 🚀 Running the Project

### 1. Wire the Hardware

Follow the pin tables above for both boards, then connect the two MCP2515 modules with CANH–CANH and CANL–CANL.

### 2. Upload the Sketches

Open each sketch in the Arduino IDE, select **ESP32 Dev Module** and the correct port, then upload:

- `transmitter/transmitter.ino` → ESP32 #1 (transmitter)
- `receiver/receiver.ino` → ESP32 #2 (receiver)

### 3. Test the System

1. Power both boards. The transmitter runs an LED and buzzer test, and the OLED shows **Press START to play**.
2. Turn the potentiometer to check the difficulty levels.
3. Press **START** and play a match, including one early press and one round with no press.

Open the Serial Monitor at **115200 baud** to see `CAN init OK` or `CAN init FAILED` on either board.

---

## 🎮 How to Play

1. The Game Master turns the potentiometer to set the difficulty. **Clockwise is harder** (longer, less predictable wait) and **counter-clockwise is easier**.
2. Press **START** on the receiver. All five LEDs turn on.
3. The LEDs turn off one by one, starting with LED 5, with a short beep each.
4. After the last LED is off, wait for the random delay. **Do not press yet.**
5. When all five LEDs turn on together with the long, higher beep, **press your button as fast as you can**.
6. The first press wins the point, and the OLED shows the winner and the reaction time.
7. Pressing before GO is a **false start**, and the other player gets the point.
8. The first player to reach **3 points** wins the match.

---

## 📡 CAN Messages

CAN runs at **500 kbps** with standard 11-bit IDs.

| ID | Direction | Data | Meaning |
|---|---|---|---|
| `0x100` | Transmitter → Receiver | `data[0]` = 1 (Player 1) or 2 (Player 2) | Button press |
| `0x200` | Receiver → Transmitter | `data[0]` = LED mask (bit 0 = LED 1 … bit 4 = LED 5)<br>`data[1]` = sound event | LED and buzzer command |

Sound events in `data[1]`:

| Value | Name | Transmitter action |
|---|---|---|
| 0 | `EV_NONE` | No sound |
| 1 | `EV_STEP` | Short 1000 Hz beep (an LED turned off) |
| 2 | `EV_GO` | Long 2500 Hz beep (all LEDs on, GO) |

Lower CAN IDs have higher priority, so a button press (`0x100`) always wins bus arbitration over an LED command (`0x200`) if both are sent at the same time.

---

## 🧠 How It Works

1. While idle, the player may turn the potentiometer to set the difficulty (Easy, Medium, or Hard). This sets the longest random wait, from 1.5 to 5 seconds.
2. Pressing START on the receiver lights all five LEDs.
3. Every 700 ms one LED turns off, starting with LED 5, with a short 1000 Hz beep.
4. When all LEDs are off, the receiver waits a random time between 500 ms and the chosen maximum.
5. All five LEDs then turn on with a long 2500 Hz beep, and the receiver starts timing.
6. The transmitter sends each button press immediately, using a 30 ms debounce.
7. The first press after GO wins, and the OLED shows the player and the reaction time.
8. A press before GO is a false start. Presses in the first 400 ms of a round are ignored.
9. If nobody presses within 3 seconds of GO, no point is given.
10. The result stays for 4 seconds, then the game returns to idle. Scores reset after a player reaches 3 points.

**Reaction time** is `t_arrival − t0`, where `t0` is saved with `micros()` right when the GO command is sent and `t_arrival` is taken when the button press frame is read. Both are measured on the receiver, and both players' presses travel the same CAN path, so any small delay is the same for both.

---

## ⚠️ Notes & Limitations

- The OLED is **not redrawn at the GO moment**, because an I2C redraw takes several milliseconds and would affect the timing. Players watch the five LEDs for GO.
- The reaction time includes a small, constant CAN and polling delay that is the same for both players, so the result is fair but not an absolute hardware measurement.
- The INT pin of the MCP2515 is not used. Both boards poll the module for new messages.
- Player buttons are ignored while the game is idle. Only the START button starts a round.
- Pressing START on the result screen skips the wait and starts the next round right away.

---

## 🎬 Demo Video

[Watch the project demo](https://drive.google.com/file/d/1nn9tfzC7E9tq6Y1qLrD2ToO0I7oA43vY/view?usp=drive_link)

---

## 📄 License

This project is for personal and academic use. Modify and extend freely.
