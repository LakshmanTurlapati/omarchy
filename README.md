# Omarchy Craft (`omarchy-minecraft`)

Omarchy Craft is a Minecraft-themed fork of [Omarchy](https://github.com/omacom/omarchy). It keeps Omarchy's architecture, commands, and desktop, and starts new users on an original Minecraft-inspired theme: creeper green on deepslate and obsidian, with diamond, gold, redstone, and oak accents.

Upstream Omarchy is a beautiful, fun & agentic Linux distribution by DHH. Read more at [omarchy.org](https://omarchy.org). This fork tracks the `quattro` branch and credits [`omacom/omarchy`](https://github.com/omacom/omarchy) as the source of the system.

## Minecraft theme

The bundled `minecraft` theme follows the same layout as the other themes in [`themes/`](themes/): a `colors.toml` palette, generated app configs, a Hyprland override for square corners and a thicker creeper-green border, shell section overrides for blocky borders, and original pixel wallpapers in `themes/minecraft/backgrounds/`.

| Role | Color |
|------|--------|
| Accent / creeper green | `#4aed54` |
| Grass | `#55aa33` |
| Diamond | `#4aedd9` |
| Gold | `#fcdb5c` |
| Redstone | `#e0463a` |
| Oak / dirt | `#c48a4a` |
| Deepslate background | `#1a1c1a` |
| Obsidian | `#0b0c0b` |

New installs of this fork start on Minecraft. Hardware-specific themes still win when a machine matches one, the same way upstream Omarchy chooses a default.

## Apply the theme

On Omarchy Craft:

```bash
omarchy theme set minecraft
# or
omarchy theme minecraft
omarchy theme minecraft --branding
```

On an existing Omarchy install, copy the theme from this repository and apply it:

```bash
git clone --branch quattro https://github.com/LakshmanTurlapati/omarchy.git
mkdir -p ~/.config/omarchy/themes
cp -a omarchy/themes/minecraft ~/.config/omarchy/themes/
omarchy theme set minecraft
```

`--branding` writes this fork's About and screensaver art into `~/.config/omarchy/branding/`. Restore the previous art with `omarchy branding about reset` and `omarchy branding screensaver reset` after those commands are pointed at the art you want.

Wallpapers live in the theme and cycle with `Super + Ctrl + W`, as with any Omarchy theme.

## The Omarchy Manual

The manual lives in [`manual/`](manual/), which is its authoritative source.

- [Welcome to Omarchy!](manual/01-welcome-to-omarchy.md)

**Installing**

- [Installing Omarchy](manual/02-getting-started.md)
- [Supported Hardware & Virtual Machines](manual/03-omarchy-on.md)
- [Dual Boot with Windows](manual/04-dual-boot-install.md)
- [Mac Support](manual/05-mac-support.md)
- [Unattended Installs](manual/06-unattended-installs.md)

**The Desktop**

- [Coming From Mac or Windows](manual/07-coming-from-mac-or-windows.md)
- [Windows & Workspaces](manual/08-navigation.md)
- [The Top Bar](manual/09-the-top-bar.md)
- [Hotkeys](manual/10-hotkeys.md)
- [Clipboard](manual/11-unified-clipboard-history.md)
- [Notifications & Notices](manual/12-notices.md)
- [Reminders](manual/13-reminders.md)
- [Screenshots & Recording](manual/14-screenshots-recording.md)
- [Text Extraction & Dictation](manual/15-text-extraction-dictation.md)
- [Toggles, Idle & the Screensaver](manual/16-toggles-idle-screensaver.md)

**Apps**

- [Installing and Removing Software](manual/17-other-packages.md)
- [Browsers](manual/18-browsers.md)
- [Web Apps](manual/19-web-apps.md)
- [Desktop Apps](manual/20-guis.md)
- [Filling Out and Signing PDFs](manual/21-filling-out-pdfs.md)
- [Commercial Apps & Services](manual/22-commercial-apps-services.md)
- [Gaming](manual/23-gaming.md)
- [Windows VM](manual/24-windows-vm.md)

**Terminal & Development**

- [Terminal](manual/25-terminal.md)
- [Prompt](manual/26-prompt.md)
- [Shell Tools](manual/27-shell-tools.md)
- [Shell Functions](manual/28-shell-functions.md)
- [Terminal Apps](manual/29-tuis.md)
- [Neovim](manual/30-neovim.md)
- [Development Tools](manual/31-development-tools.md)
- [AI Agents](manual/32-ai.md)
- [The omarchy Command](manual/33-omarchy-cli.md)

**Hardware**

- [Monitors](manual/34-monitors.md)
- [Keyboard, Mouse, Trackpad](manual/35-keyboard-mouse-trackpad.md)
- [Networking](manual/36-networking.md)
- [Power, Sleep & Hibernation](manual/37-system-sleep.md)
- [Hardware Authentication](manual/38-hardware-authentication.md)

**Making It Yours**

- [Themes](manual/39-themes.md)
- [Backgrounds](manual/40-backgrounds.md)
- [Fonts](manual/41-fonts.md)
- [Branding](manual/42-branding.md)
- [Making Your Own Theme](manual/43-making-your-own-theme.md)
- [Configuration Files (Dotfiles)](manual/44-dotfiles.md)
- [Common Tweaks](manual/45-common-tweaks.md)
- [Shell Plugins](manual/46-shell-plugins.md)

**Keeping It Safe**

- [Updates](manual/47-updates.md)
- [System Snapshots](manual/48-system-snapshots.md)
- [Security](manual/49-security.md)

**Help**

- [Troubleshooting](manual/50-troubleshooting.md)
- [FAQ](manual/51-faq.md)

## License

Omarchy is released under the [MIT License](https://opensource.org/licenses/MIT). This fork keeps that license and the upstream copyright.
