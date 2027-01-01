# Deluge SD card

work in progress 

Download the zip from the [Releases page](../../releases) unzip it, and copy it onto an empty FAT32 SD card (or your existing one but you might get duplicate samples from the factory ones). 

The samples are in a separate private repo linked as a git submodule. theyre big so keeping them here would use my free allowanxe in 10 clones, releases dont seem limited the same way.


| Folder in `card` | What's in it |
| --- | --- |
| `KITS/Factory`, `SYNTHS/Factory` | The original factory presets |
| `KITS/COMMUNITY`, `SYNTHS/COMMUNITY` | The community firmware 1.2 preset competition pack |
| `SONGS/Demos` | Demo songs |
| `SAMPLES` | All samples (only when downloaded via the release) |
| `MIDI_DEVICES/DEFINITION` | Names of the MIDI controls on other instruments |

Everyone whose work is on the card is listed in [CREDITS.md](card/CREDITS.md)

## Working on the card

If youre adding a synth or a song using only the factory samples in the paths from this repo then just send the song.
a PR is ideal but sending on discord or whatever else is fine too.

If you have to add samples then its a bit more complicated. Github has a 10gb free download limit per month so
I cant put them in this repo directly. 

To avoid that the samples are in Git LFS in a separate private repository so that public downloads don't use up my LFS allowance. Theyre kept in step via git so I can make sure names and paths all match.
 
I can give access to that repo out if you want to do a big update, otherwise open a pr and attach any samples as a zip? Idk I guess we'll see what works

Any samples added must be free to share! (public domain, cc-by-sa, cc by-nc-sa, whatever) 


### notes for me so I dont forget next time I try to do this:

From my mac repo with the samples already downloaded to it or like 9x a month from anywhere else:
```sh
git pull && git submodule update --init
python3 tools/build_zip.py
gh release create vX.Y.Z build/DelugeSDCard.zip --draft --generate-notes
```


