# Terminal basics (5 minutes)

A terminal lets you give commands by typing. You are always "inside" one folder.

| I want to… | Type | Example |
|---|---|---|
| See where I am | `pwd` | `/home/anna` |
| List what is here | `ls` | `Documents  Downloads` |
| Enter a folder | `cd <folder>` | `cd Documents` |
| Go up one level | `cd ..` | |
| Go to my home folder | `cd ~` | |
| Create a folder | `mkdir <name>` | `mkdir my-project` |
| Show a file's text | `cat <file>` | `cat notes.md` |
| Clear the screen | `clear` | |

## Five habits that save time

- **Tab** completes names. Type `cd Docu` then press `Tab`.
- **Arrow up** brings back the previous command.
- **Ctrl + C** stops a command that is stuck.
- **Spaces in names** need quotes: `cd "My Documents"`. Better: avoid spaces in project folders.
- Nothing happens until you press **Enter**. Nothing is sent anywhere by typing a command; the terminal only acts on your own computer.

## Windows paths in Git Bash

Git Bash writes `C:\Users\anna` as `/c/Users/anna`. You can drag a folder into the window to paste its path.

## Safe to try

```bash
mkdir terminal-test
cd terminal-test
pwd
cd ..
```

If this works you are ready. Back to [Setup](README.md).
