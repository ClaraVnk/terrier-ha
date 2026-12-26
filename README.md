<p align="center">
  <img src="https://raw.githubusercontent.com/ClaraVnk/nabaztag/main/images/nabaztag.jpg" alt="Nabaztag" height="150">
  &nbsp;&nbsp;&nbsp;
  <img src="https://raw.githubusercontent.com/ClaraVnk/nabaztag/main/images/home-assistant.png" alt="Home Assistant" height="48">
</p>

<h1 align="center">Le&nbsp;Terrier&nbsp;&nbsp;×&nbsp;&nbsp;Home&nbsp;Assistant</h1>

<p align="center">
  <strong>A 2006 Wi-Fi rabbit, as proper Home Assistant devices.</strong><br>
  <sub>Entities, not REST calls, for a rabbit on Le Terrier.</sub>
</p>

<p align="center">
  <a href="https://github.com/hacs/integration"><img src="https://img.shields.io/badge/HACS-Default-41BDF5?style=flat-square&logo=home-assistant&logoColor=white" alt="HACS default repository"></a>
  <a href="https://github.com/ClaraVnk/terrier-ha/releases"><img src="https://img.shields.io/github/v/release/ClaraVnk/terrier-ha?style=flat-square&color=41BDF5&display_name=tag&sort=semver" alt="Latest release"></a>
  <a href="https://github.com/ClaraVnk/terrier-ha/actions"><img src="https://img.shields.io/github/actions/workflow/status/ClaraVnk/terrier-ha/validate.yml?style=flat-square&label=checks" alt="Checks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-blue?style=flat-square" alt="License: Apache 2.0"></a>
  <img src="https://img.shields.io/badge/hardware-Nabaztag%3Atag%20v2-orange?style=flat-square" alt="Nabaztag:tag v2">
  <img src="https://img.shields.io/badge/Karotz-works-44cc11?style=flat-square" alt="Karotz: works">
  <img src="https://img.shields.io/badge/v1-beta-dbab09?style=flat-square" alt="Nabaztag v1: beta">
  <img src="https://img.shields.io/badge/TagTagTag-beta-dbab09?style=flat-square" alt="TagTagTag: beta">
  <img src="https://img.shields.io/badge/protocol-Violet-6f42c1?style=flat-square" alt="Violet protocol">
  <img src="https://img.shields.io/badge/config-UI%20only-44cc11?style=flat-square" alt="UI configuration">
  <img src="https://img.shields.io/badge/dependencies-none-3776AB?style=flat-square&logo=python&logoColor=white" alt="No extra dependencies">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/breathes-live-success?style=flat-square" alt="breathes">
  <img src="https://img.shields.io/badge/speaks-live-success?style=flat-square" alt="speaks">
  <img src="https://img.shields.io/badge/belly%20%26%20nose-live-success?style=flat-square" alt="belly and nose">
  <img src="https://img.shields.io/badge/podcasts-live-success?style=flat-square" alt="podcasts">
  <img src="https://img.shields.io/badge/rabbit%20mail-live-success?style=flat-square" alt="rabbit to rabbit mail">
  <img src="https://img.shields.io/badge/push--to--talk-live-success?style=flat-square" alt="push to talk">
  <img src="https://img.shields.io/badge/asks%20a%20model-live-success?style=flat-square" alt="asks a model">
  <br><sub>every capability above verified against a real Nabaztag:tag&nbsp;v2 🐰</sub>
</p>

---

The **Nabaztag** is a Wi-Fi rabbit from 2005–2006 by Violet. It has ears that
turn, five belly LEDs, a nose, a speaker and a microphone, and it speaks a
protocol that nobody has run a server for since the company died around 2011.

**[Le Terrier](https://terrier.cyberloutre.fr)** is that server, brought back.
This integration is how Home Assistant talks to it.

> [!NOTE]
> **Karotz (v3, 2011): it works. Nabaztag v1 (2005) and TagTagTag: beta.** All
> join Le Terrier and show up here like a Nabaztag:tag, through the same API.
> A **v1** speaks and moves its ears (it has no microphone, no RFID, and acts
> at its next poll, a few seconds later); the first real one was adopted on
> 17 November 2026. A **Karotz** runs a small client that adopts it like a
> v2 — speech, ears, its LED, sleep, the head button and Ztamps; on Terrier OS
> it joins WPA3 networks. A **TagTagTag** (a Nabaztag:tag on Pynab) keeps Pynab
> and runs the Terrier's client beside it.
> The guides: [Karotz](https://terrier.cyberloutre.fr/karotz) ·
> [v1](https://terrier.cyberloutre.fr/v1) · [TagTagTag](https://terrier.cyberloutre.fr/tagtagtag).
> Have one? [Tell us how it goes](https://github.com/ClaraVnk/nabaztag/issues/new?title=I%20have%20a%20Nabaztag%20v1%20%2F%20Karotz%20%2F%20TagTagTag).

> **Why not talk to the rabbit directly?** Because you cannot. The hardware
> speaks plain HTTP and XMPP from 2006 — no TLS, ever — and it expects a
> server to hold an open XMPP session and answer `violet:iq:sources` before it
> will accept a single command. A Terrier holds that session. This integration
> talks to the Terrier.

### 👀 What it looks like

<p align="center">
  <img src="docs/dashboard.png" alt="A dashboard with the nightlight, sleep, the morning weather and the schedule" width="860">
</p>
<p align="center">
  <img src="docs/device.png" alt="The rabbit's device page in Home Assistant: controls, sensors, and a link back to its warren" width="560">
  <img src="docs/schedule.png" alt="The rabbit's settings as entities: morning weather, alarm, night mode, personality" width="290">
</p>
<p align="center">
  <img src="docs/integration.png" alt="The integration page: one bridge, one device and its entities" width="500">
  <img src="docs/config-flow.png" alt="The setup dialog asking for a warren address and an API token" width="350">
</p>

<sub>A real Home Assistant against a real Nabaztag:tag&nbsp;v2 — only the MAC address is masked. Shown in French; the integration ships English and French.</sub>

### ✨ What you get

- 🐰 **One device per rabbit**, with its firmware version and serial where
  Home Assistant expects them
- 💡 **The belly as a light** — on, off, colour, brightness
- 🔴 **The nose, the ears and a counter** you can point at anything: parcels
  in transit, open tickets, days until the holidays
- 👂 **Where the ears are** — a left and a right sensor (0 upright, 10 flat),
  whoever moved them: an automation, the app, or a hand
- 😴 **Sleep as a switch** — real hardware sleep, not a software mute
- ⏰ **Its whole schedule as entities** — morning weather, alarm, hourly
  chime, night mode, nightlight, daily podcast
- 🎚️ **Its settings as selects and numbers** — personality, speaking speed,
  nightlight colour and brightness, and its **volume** (0–100 %, a radio
  playing starts again at the new volume)
- 🗣️ **It speaks** — `terrier.speak`, `terrier.notify` (belly, nose, counter,
  jingle and a sentence in one call), radio, podcasts, jingles, and mail to
  other rabbits
- 🤖 **It answers** — `terrier.ask` puts a question to a model with your own
  key, and `terrier.listen` is push-to-talk: one sentence, transcribed,
  answered out loud
- 🗓️ **It looks after you** — `terrier.reminder_add` (a treatment reminder can
  wait for a press on the rabbit's head, then warn a relative), birthdays,
  the morning agenda, the name day, a joke of the day, a bedtime story, and
  weather warnings, bad air and pollen on its belly (or aloud)
- 🚌 **The next departures** from your stop, anywhere in France or
  Switzerland — `terrier.transport_stop`, then `terrier.tell` with
  `what: transport`
- 🫳 **Its head as a button** — `terrier.button_bind` maps a click, a double
  click or a long press to the same actions as a tag
- 🍅 **A pomodoro on its head** — bind a gesture to `pomodoro`: *"Concentration
  maximale !!!"* in a cartoon voice, then a jingle when the break is due
- ☀️ **A morning briefing** — weather, agenda, alerts, departures and headlines
  in three sentences by your AI (the *Morning briefing* switch)
- 🏠 **What happened at home** — automations note the day with
  `terrier.journal_add`; `terrier.tell` with `what: home_summary` sums it up
- 🤖 **An AI that acts** — asked out loud, the rabbit can put the radio on, set
  a reminder or the alarm (the *AI may act on the rabbit* switch)
- 📣 **Any service, now** — `terrier.tell`: joke, name day, departures, story,
  agenda, alerts, weather, clock, wake-up, pomodoro, briefing, home_summary;
  `terrier.now`: the rabbit page's own buttons — **tai chi**, story, joke,
  horoscope, name day, briefing, agenda, news, transport, weather, time,
  compliment (tai chi is also a button)
- 🧠 **A mind of its own (beta)** — Home Assistant's own AI decides whether
  something in the house is worth saying, only to someone in the rabbit's
  room; your home never leaves Home Assistant ([below](#-the-rabbits-mind-beta))
- ⬆️ **Its updates where Home Assistant shows them** — the firmware (and
  Terrier OS on a Karotz) as update entities, installed version and the one
  the Terrier offers. The *Install* button appears only with a token limited
  to the rabbit whose **install its updates** box is ticked on the
  Integration page (never ticked by default); otherwise the update links to
  the rabbit's page. The box is chosen when the token is made: to add it,
  make a new limited token with it ticked and revoke the old one; Home
  Assistant asks for the new token and reloads with its rights. A full
  token never installs updates
- 📊 **Diagnostics that explain a flaky rabbit** — availability, disconnects,
  session length, round-trip time

> **API keys are the one thing this cannot set.** Home Assistant would have to
> hold one to send it, and a key pasted into an automation ends up in a YAML
> backup. They stay on the warren's own settings page.

### 🗺️ What one rabbit becomes

<p align="center">
  <img src="docs/entities.svg" alt="One rabbit becomes one device, 8 sensors, 30 switches, 16 times, 10 selects, 6 numbers, a light, 4 buttons, a binary sensor, up to 2 updates and 24 services." width="860">
</p>

<sub>Most of the schedule entities ship disabled — enable the ones you want from the device page, rather than meeting thirty-three at once.</sub>

<sub>That is a Nabaztag:tag. A v1, a Karotz or a TagTagTag gets only what its kind can do (the warren says which, since 0.6.1): a v1 has no volume, no microphone, no RFID, so no entity pretends otherwise.</sub>

### 📦 Install

<a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=ClaraVnk&repository=terrier-ha&category=integration"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Open your Home Assistant instance and open this repository inside HACS."></a>
&nbsp;
<a href="https://my.home-assistant.io/redirect/config_flow_start/?domain=terrier"><img src="https://my.home-assistant.io/badges/config_flow_start.svg" alt="Open your Home Assistant instance and start setting up a new integration."></a>

**Through HACS** (recommended)

It is in the HACS default repositories: no custom repository to add.

1. HACS → search for **Le Terrier (Nabaztag)**
2. Install it, then restart Home Assistant.
3. **Settings → Devices & services → Add integration → Le Terrier**

**By hand**

Copy `custom_components/terrier/` into your `config/custom_components/` and
restart.

### 🔑 Setting it up

You need two things, and the form asks for exactly those two:

| | |
|---|---|
| **Terrier address** | `https://terrier.cyberloutre.fr` |
| **API token** | From the Terrier's **Integration** page. Starts with `trr_`, shown once |

The token is checked before the entry is created — an integration that sets up
cleanly and then fails forever is worse than one that refuses at the door. If
the token is later revoked, Home Assistant asks for a new one rather than
going quiet.

### 🧠 The rabbit's mind (beta)

Off by default. When something a person in the room would notice happens —
someone arriving, a machine finishing, a shutter closing — the AI you already
use in Home Assistant decides whether the rabbit says something, and what.
Any provider Home Assistant knows: it goes through an **AI Task** entity
(Home Assistant 2025.8 or later).

**Your home stays in Home Assistant.** The AI you chose sees what you picked;
the Terrier receives only the sentence and the ears, as from any automation.

- **Settings → Devices & services → Le Terrier → Configure**: turn the mind
  on, choose the AI Task entity, **what it notices** (state changes, never
  readings) and **what it knows about the home** (the causes: a bedroom
  shutter closed in the afternoon tells it someone is asleep), and a daily
  cap of calls to the AI, shared by every rabbit.
- **On each rabbit's device**: its **Mind** — off, discreet, chatty or
  mischievous. A rabbit whose mind is off never speaks for it.
- **It speaks only to someone in its room.** Put each rabbit's device in its
  room (area), with a presence sensor there: an occupancy or presence sensor,
  a motion sensor, a camera's person detection. Nobody there, or no such
  sensor in its room: it stays silent, and the AI is not even asked.
- Every decision, silence included, is an event `terrier_mind` you can watch
  in **Developer tools → Events** to tune a character.
- Any failure (no answer, the cap reached, an odd reply) is silence; an ear
  is never sent past 10 (lying flat).

### 🤖 Examples

Something arrived:

```yaml
action: terrier.notify
target:
  device_id: !input rabbit
data:
  colour: blue
  jingle: ears
  counter: 1
  text: "Un colis est arrivé."
```

Wake the house with the rabbit, not a buzzer:

```yaml
action: terrier.ears
target: { device_id: !input rabbit }
data: { left: 0, right: 0 }
```

A treatment the rabbit insists on, every morning:

```yaml
action: terrier.reminder_add
target: { device_id: !input rabbit }
data:
  at: "08:00"
  text: "Prendre le traitement"
  repeat: daily
  confirm: true
  notify: a.relative@example.org
```

The next buses when the front door opens:

```yaml
action: terrier.tell
target: { device_id: !input rabbit }
data: { what: transport }
```

Keep a parcel count on the nose, from anything:

```yaml
action: number.set_value
target: { entity_id: number.my_rabbit_counter }
data: { value: "{{ states('sensor.parcels_in_transit') | int }}" }
```

> **No automation needed at all?** The Terrier also mints a plain URL that sets
> the counter — for anything that can call a URL but cannot send an
> authorization header. It is on the rabbit's page.

### 📝 Notes

#### Why the schedule is entities and not a settings page

Turning the morning weather on at 07:30 is the half of a rabbit an
automation most wants to reach, and until v0.2.0 it needed a browser. Most
of those entities ship disabled — enable the ones you want from the device
page, rather than meeting thirty-three at once.

#### Why the nose has three states

The bytecode lights the nose violet from a count of waiting messages: one blink
at one, two blinks at two and above (`info.mtl:173`). The "nose" and the
"unread counter" are **one register on the hardware**, not two features — which
is also why setting the counter changes the nose, and why there is no digit
display anywhere on a Nabaztag.

#### Why the belly light has seven colours

Because the rabbit does. Exposing a full colour wheel would let Home Assistant
ask for a teal the hardware cannot produce; this snaps to the nearest real
colour and reports back what it actually used.

#### Why podcasts sometimes refuse an episode

The audio decoder is a **VS1003**: MP3, WMA, MIDI, WAV — and *not* AAC. Several
podcasts, Radio France among them, now serve `audio/mp4` exclusively. The
Terrier greys those out rather than streaming silence at you.

#### Availability

An entity stays **available** when the rabbit is unplugged. Its mood, its
counter and its schedule are still worth showing, and the diagnostics that
explain *why* it went away are exactly what you want at that moment. The
**Breathing** sensor is what tells you whether it is there.

### 🧩 The rest of the project

| | |
|---|---|
| [**ClaraVnk/nabaztag**](https://github.com/ClaraVnk/nabaztag) | The Home Assistant **add-on** (a fully local Violet server), **Naboot**, the signed custom firmware, **Terrier OS** for the Karotz, and Karotz and v1 support |
| [**Le Terrier**](https://terrier.cyberloutre.fr) | The hosted warren — weather, alarm, air quality, podcasts, mail between rabbits |

Le Terrier's code is private and runs only on its own server, so this
integration needs it. To keep everything on your own network, use the
Home Assistant **add-on** from [ClaraVnk/nabaztag](https://github.com/ClaraVnk/nabaztag)
instead: it is a whole local Violet server with its own Home Assistant
services, and this integration does not connect to it.

### 🤝 Contributing

Issues and pull requests are welcome, especially from anybody with a rabbit
and a network that misbehaves — that is where the interesting bugs live. If
you are reporting one, the **diagnostics** sensors are the useful thing to
include.

How to run the checks, the contract test and a release: [RUNBOOK.md](RUNBOOK.md).

### 📄 Licence

Apache 2.0. Nabaztag and Violet are trademarks of their respective owners; this
project is not affiliated with them.
