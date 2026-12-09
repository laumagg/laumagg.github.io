---
layout: project
permalink: /projects/sara-rescue/

# Redesign fields: see ARCHITECTURE.md, "Project front matter"
lang: en
ref: sara-rescue
category: work
order: 10
flagship: true
card:
  role-tag: Product Owner
# Detail block: values from Laura (content-proposals/indra.md, 2026-12-09)
detail:
  my-role: Product Owner and Developer
  organisation: Indra (Defense, Centre of Excellence León)
  team-size: 2

title: SARA – Pilot
subtitle: AI Helicopter Rescue Simulator (MVP)
intro: A VR simulator where a trainee winch operator works with an AI helicopter pilot by voice to carry out a sea rescue.
header-image: /uploads/headers/nh90.jpg
year: 2026
location: León, Spain
platform: Pico XR, motion platform

tech:
  - Unity
  - C#
  - Whisper (speech-to-text)
  - LLM
  - Piper (text-to-speech)
---

In search-and-rescue hoist operations, a mission succeeds or fails on how well the winch operator and the pilot coordinate. Training that coordination today needs a real crew and real flight hours, so it is expensive and hard to schedule.

SARA puts the trainee in a VR helicopter cabin as the winch operator. An AI pilot flies the aircraft. The trainee speaks to it by push-to-talk: they confirm the mission, ask for positioning, and call out the hover over the target. Then they lower the cable about 50 m to a survivor in the water, hook them on and hoist them aboard before returning to base. Each run follows a complete rescue flow from takeoff to mission close.

The AI is the core of the product. The trainee talks to SARA in natural speech instead of choosing from scripted menus, and SARA turns those orders into flight actions. It also refuses unsafe commands. This lets one person train crew coordination without a second crew member.

As Product Owner, I defined the MVP scope around one goal: proving that an AI agent can act as a pilot the trainee coordinates with by voice.
