# Deluge SD card

The starter SD card for the Synthstrom Audible Deluge running the community firmware: presets, samples, demo songs and MIDI device definitions, laid out as they are on the card.

**Just want the card?** Download the zip from the [Releases page](../../releases) and unpack it onto an empty FAT32 SD card. GitHub's green "Code" button doesn't include the samples.

| Folder | What's in it |
| --- | --- |
| `KITS/00 Factory`, `SYNTHS/00 Factory` | The presets from the original factory card. The number keeps them first in the list, so a new song still starts with "000 Rich Saw Bass" |
| `KITS/COMMUNITY`, `SYNTHS/COMMUNITY` | The community firmware 1.2 preset competition pack |
| `SONGS/Demos` | Demo songs |
| `SAMPLES` | All samples, in a private repository linked here as a submodule |
| `MIDI_DEVICES/DEFINITION` | Names of the MIDI controls on other instruments |

Everyone whose work is on the card is listed in [CREDITS.md](CREDITS.md). Anything added needs a credit there too.

## Working on the card

The samples are in Git LFS in a separate repository, so that public downloads don't use up its LFS allowance. Each commit here points to one exact commit of the samples, which keeps presets, songs and samples in step. With access to the samples repository:

```sh
git clone --recurse-submodules https://github.com/m-m-adams/DelugeSDCard
```

To change samples, commit and push inside `SAMPLES` first, then commit the presets and the updated `SAMPLES` link here together. Keep sample paths stable, because people's saved songs refer to them.

```sh
python3 tools/check_card.py   # missing samples, uncredited work, names the card can't hold
python3 tools/build_zip.py    # runs the check, then writes build/DelugeSDCard.zip
```

### Releasing

Build the zip on your own computer, where the samples are already downloaded, and put it on a draft release:

```sh
git pull && git submodule update --init
python3 tools/build_zip.py
gh release create v0.2 build/DelugeSDCard.zip --draft --generate-notes
```

Publishing the draft creates the tag. To have GitHub build the zip and make the draft instead, run "Release card zip" by hand from the Actions page and give it a version. It takes the samples from the last release and downloads only new or changed ones from Git LFS. It needs a read-only deploy key for the samples repository in the Actions secret `SAMPLES_DEPLOY_KEY`.
