# digital_logic_sim_arithmetic_computer
## Introduction:<br>
uses sebastian lagues digital logic simulation project to create a small computer that uses its own machine code instruction and can store up to 16 8bit number and do logic and arithmetic to them and store them back in the main memory.
## How to Use

### 1. Download & Install
1. Download **Digital Logic Sim** from Sebastian Lague's official page: https://sebastian.itch.io/digital-logic-sim
2. Download this repository ([Direct ZIP Download](https://github.com/conordes/digital_logic_sim_arithmetic_computer/archive/refs/heads/main.zip)) and extract the folder.
3. Double-click **`install_project.bat`** to automatically copy `arithmetic_computer` into your Digital Logic Sim projects folder (`%USERPROFILE%\AppData\LocalLow\SebastianLague\Digital-Logic-Sim\Projects`).

### 2. Generate Machine Code (Optional)
1. Open a terminal inside the `compiler` folder and run:
   ```bash
   python compiler.py

<ins>How to use the arithmetic computer:<br></ins>
1. Once downloaded and setup finished select Digital-Logic-Sim.exe which will open to the entrance screen.
  <img width="956" height="545" alt="image" src="https://github.com/user-attachments/assets/bad9afb4-5ec5-445d-b54e-d7c989de09ab" />

2. Select Open Project and select arithmetic_computer and then select the open button.
  <img width="944" height="536" alt="image" src="https://github.com/user-attachments/assets/7d36b140-995e-4fd4-899d-2f7d71abdf0b" />
  

3. You will enter to a blank screen look at the bar at the bottom and right click on Computer and select open.
  <img width="953" height="535" alt="image" src="https://github.com/user-attachments/assets/5a063f37-207b-48fb-a1f2-d1d102427ee9" />
  
4. Now you can see a top ROM and Bottom ROM, this will be where the machine code instruction will go, you can also see a input number this will be where you add     the number of rows your machine code is +1,
  this is so the computer can loop through the machine code in order.
  <img width="937" height="150" alt="image" src="https://github.com/user-attachments/assets/e45a16b2-8000-42f7-9f38-252c411deb3f" />
  
5. Once you get the machine code needed from the compiler.py select the top or bottom Rom depending on which section you are one select clear all copy the codes      from the compiler and then select paste all in the selected Rom.
   <img width="650" height="449" alt="image" src="https://github.com/user-attachments/assets/2ab001d0-33e5-4d03-af62-262ceefd84af" />

<ins>How to use the compiler:<br></ins>
1. In the Digital-Logic-Sim you have downloaded go into the compiler folder then select the compiler.py file.
   <img width="527" height="117" alt="image" src="https://github.com/user-attachments/assets/e1fbc0c5-5415-46dc-b867-6ec7ab2fe501" />

2. Follow the instructions and write the machine code , once finished write done and the output will give the machine code instructions,
   these will split between the top Rom and Bottom Rom allowing you to  paste the codes in accordingly.
   <img width="485" height="244" alt="image" src="https://github.com/user-attachments/assets/e8211c2a-e734-4d08-8068-45092fe83d24" />

## Machine code instruction set

### How to Write Instructions
Every line in `compiler.py` takes **4 parts**:
`<instruction> <address1> <address2> <address3>`

* **`#`** = Use a raw number (`0`–`127`), e.g., `#5`
* **`r`** = Use a RAM register (`r0`–`r15`, where `r0` is the output), e.g., `r1`
* **`0`** = Leave an unused address empty (e.g., `load #5 0 r1`)

---

### Instruction Codes

| Instruction | Machine Code | What It Does | Example |
| :--- | :--- | :--- | :--- |
| **`xor`** | `00000000` | `address1 ^ address2` → `address3` | `xor r1 r2 r0` |
| **`or`** | `00000001` | `address1 \| address2` → `address3` | `or r1 r2 r0` |
| **`and`** | `00000010` | `address1 & address2` → `address3` | `and r1 r2 r0` |
| **`not`** | `00000011` | `~address1` → `address3` | `not r1 0 r0` |
| **`alltrue`** | `00000100` | Checks if all 8 bits of `address1` are `1` → `address3` | `alltrue r1 0 r0` |
| **`anytrue`** | `00000101` | Checks if any bit of `address1` is `1` → `address3` | `anytrue r1 0 r0` |
| **`lshift`** | `00000110` | `address1 << address2` → `address3` | `lshift r1 #1 r0` |
| **`rshift`** | `00000111` | `address1 >> address2` → `address3` | `rshift r1 #1 r0` |
| **`mul`** | `00001000` | `address1 * address2` → `address3` | `mul r1 r2 r0` |
| **`add`** | `00001001` | `address1 + address2` → `address3` | `add r1 r2 r0` |
| **`cmp`** | `00001010` | Compares `address1` and `address2` → `address3` | `cmp r1 r2 r0` |
| **`sub`** | `00011001` | `address1 - address2` → `address3` | `sub r1 r2 r0` |
| **`load`** | `00011111` | Saves number `address1` into register `address3` | `load #5 0 r1` |

# Video example<br>

https://github.com/user-attachments/assets/6e3d928b-18e3-4364-93fd-6e2591accfbc


