<div align="center">

<img src="data/screenshots/README-icon.png" width="128" height="128" alt="Numo icon">

# Numo

**Mental math training**

<img src="data/screenshots/readme.png"  width="1080" height="700"  alt="Main page">

</div>

## About the project 🧠

**Numo turns mental math into a quick and fun game.** Tasks come one after another, answers are checked instantly, and the interface keeps you focused on the task at hand. Choose one of four modes, a pre-set difficulty level, or create your own configuration and practice at your own pace.

Numo isn't just an app for mental math exercises, but also offers comprehensive game statistics. The app features four modes: survival, timed, timed with a bonus, and number of tasks. For each mode, you can choose one of three preset difficulty levels or create your own configuration. In custom difficulty mode, you select the mathematical operations (addition, subtraction, multiplication, division, integer division, and remainder) and the number ranges for each one. All game sessions are saved, and the statistics section displays an overview, your best results for each mode and difficulty level, and a list of recent matches with details for any session.

### Game modes

- **Survival Mode:** Solve tasks until you run out of lives. The number of mistakes you can make is set in the settings. This mode tests your attention and consistency.

- **Timer:** A countdown with a fixed time limit. Solve as many tasks as possible before time runs out.

- **Timer + Bonus:** You start with a small amount of time and earn extra seconds for each correct answer.

- **Task Count:** You must solve a set number of tasks. A clear goal that you work toward at your own pace.

### Difficulty levels

- **Easy:** addition, subtraction, and a bit of multiplication. Simple operations using small numbers, with no negative numbers.
- **Medium:** precise division is introduced. Numbers become larger, problems more complex, and addition and subtraction operations may involve negative values.
- **Hard:** integer division and mod are introduced, and negative numbers may now appear in multiplication and division operations.
- **Custom:** Complete control over the task. Choose any combination of operations, set custom number ranges for each, and specify whether subtraction results are allowed to be negative. There are, however, a few constraints: at least one operation must remain enabled, and each range must span a minimum of five values.

### Statistics

Each session is saved: the result, accuracy, and time taken. The statistics window displays an overview, the best results for each mode and difficulty level, and a list of recent matches—the number of which can be customized in the settings. Click on any recent match or best result to view the details of that gaming session. Data can be exported and imported in JSON format, and deleted at any time.

 ## Technologies 🌟

- Python 3.12+
- GTK 4.20+
- Libadwaita 1.8+
- PyGObject
- Meson

> *Versions are approximate. The application was developed and tested on newer versions: Python 3.14, GTK 4.24, libadwaita 1.10 (GNOME 51).*

## Installation and Setup 🛠

### From Releases

Pre-built Flatpak packages for **x86_64** and **ARM64** are available in the [Releases](https://github.com/Nu-nik-kak-nik/Numo/releases) section.

Before installing, make sure the Flathub repository is added to your system (GNOME Runtime is pulled from there if necessary):

```bash
flatpak remote-add --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
```

1. Download the package for your architecture.

2. Open a terminal in the folder where the file was downloaded (for example, `~/Downloads`), and install it:

```bash
cd ~/Downloads
flatpak install numo-*.flatpak
flatpak run io.github.Nu_nik_kak_nik.Numo
```

The filename depends on the release version; check the Releases section for details.

### GNOME Builder (recommended for development)

1. Install [GNOME Builder](https://flathub.org/apps/org.gnome.Builder).

2. Clone the repository:

   ```bash
   git clone https://github.com/Nu-nik-kak-nik/Numo.git
   ```

3. Open the project in GNOME Builder.

4. Click the **Run** button in the top panel.

### Building from Source (Meson)

```bash
git clone https://github.com/Nu-nik-kak-nik/Numo.git
cd Numo
meson setup builddir
ninja -C builddir
sudo ninja -C builddir install
```

> *The following are required for the build: `meson`, `ninja`, Python 3 (dev), GTK 4 (dev), libadwaita (dev), and PyGObject.*

## My first project 🎉

This is my first GNOME application built with GTK4 and libadwaita. I'm using it as an opportunity to learn modern GNOME development practices.

If you spot something that could be done better according to the GNOME way, I'd be glad to hear about it.

## License 📎

Numo is distributed under the terms of the GNU General Public License,
version 3 or later. See [COPYING](COPYING) for details.

