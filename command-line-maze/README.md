# Which Flag? A Tennis Nationality Maze

By Shreenjoy (Joy) Sengupta | IS310 Fall 2026, Group A3

My group's theme is sports becoming national culture through media, and my strand is about tennis players who switch the country they represent. In this maze you follow one real switch, Elena Rybakina going from Russia to Kazakhstan, to find the flag that was on her scoreboard when she won Wimbledon in 2022. There are wrong turns for the neutral flag and for another player who switched.

## How to play

1. Clone this repo, then `cd is310-coding-assignments/command-line-maze`
2. Unzip the maze:
   - macOS/Linux/WSL: `unzip flag-switch-maze.zip`
   - PowerShell: `Expand-Archive -Path "flag-switch-maze.zip" -DestinationPath "."`
3. `cd flag-switch-maze`
4. **PowerShell only:** run `.\hide-dotfiles.ps1` first so hidden folders act hidden. If you get a permissions error, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and then `.\hide-dotfiles.ps1`.
5. Read `START_HERE.txt` and follow the clues.

## Commands you'll need

| Command | macOS/Linux/WSL | PowerShell |
| --- | --- | --- |
| list files | `ls` | `ls` or `Get-ChildItem` |
| list hidden files | `ls -a` | `Get-ChildItem -Force` |
| read a file | `cat file.txt` | `Get-Content file.txt` |
| move into a folder | `cd folder` | `cd folder` |
| go up a level | `cd ..` | `cd ..` |

You're done when you find the file that says **YOU SOLVED IT!** Post a screenshot of it in the discussion.
