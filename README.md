# shitpost-esolang
shitpost is a modified version of the BrainFuck esolang with added operators and a stack system.

## Operators and Syntax

| Operator | Category | Description |
| :--- | :--- | :--- |
| `>` | Tape | Move the memory pointer one cell to the right |
| `<` | Tape | Move the memory pointer one cell to the left |
| `+` | Math | Increment the current cell by `1` |
| `-` | Math | Decrement the current cell by `1` |
| `*` | Math | Multiply the current cell by `2` |
| `!` | Math | Reset the current cell to `0` |
| `@` | Stack | Push the current cell's value onto the stack |
| `#` | Stack | Pop the top value off the stack into the current cell |
| `,` | I/O | Read one ASCII character from user input (`? `) into the current cell |
| `.` | I/O | Output the current cell as an ASCII character |
| `;` | I/O | Read a raw integer from user input (`# `) into the current cell |
| `:` | I/O | Output the current cell as a raw integer |
| `[` | Loops | Jump past the matching `]` if the current cell is `0` |
| `]` | Loops | Jump back to the matching `[` if the current cell is not `0` |

NESTED LOOPS DO NOT WORK
IM AWARE OF THIS
AND I WILL NEVER FIX IT

## Files

Files use the `.sp` (short for .shitpost but don't use that extension I'm not sure it works and I'm too lazy to check) extension and are loaded in the command. Alternatively files can also be loaded in the tool but... just use the command argument its so much easier.

ALSO NOTE: In the `.sp` file, newlines and spaces are IGNORED. Also, if you want a comment in your code, start it with `$ ` instead of `# ` because `#` is an operator.

## Usage

Run shitpost.py from the command line with `python shitpost.py <your program.sp>`. Alternatively you can leave the file argument out and instead input the filename at the `file? ` prompt.

NOTE: shitpost-legacy.py is the old version before file loading, it requires you to input your code as a string by typing or pasting it in. Run it with `python shitpost-legacy.py`
