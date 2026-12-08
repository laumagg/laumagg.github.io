---
layout: project
permalink: /projects/time-lab-interactive/

# Redesign fields: see ARCHITECTURE.md, "Project front matter"
lang: en
ref: time-lab-interactive
category: work
order: 40
flagship: true
card:
  image: /uploads/cuts/timelab-thumb.jpg
  outcome:
  role-tag: Tracking pipeline
# Detail block: values approved by Laura (content-proposals/time-lab-interactive.md, 2026-12-08)
detail:
  my-role: Built the real-time multi-user tracking pipeline
  organisation: Fraunhofer HHI (TiME Lab)
  team-size: 3

title: Interactive<br>
  TiME Lab
intro: A framework for co-located, multiplayer interactive experiences using real-time positional and pose tracking.
header-image: /uploads/headers/timelab.jpg
year: 2025–2026
location: Berlin, Germany
platform: Linux (TiME Lab infrastructure)

tech:
  - Python
  - C++
  - DepthAI
  - RGB-D Cameras
  - LiDAR
  - ROS
  - Unity
  - Unreal Engine
  - Real-Time Networking

team:
  developers:
    - name: Laura Amaro
      url: https://lauraamaro.eu
      role: Research and development
    - name: Fraunhofer HHI team

gallery-media-path: /uploads/timelab
# Alt text per gallery image (file name without extension), approved by Laura
gallery-alt:
  "20251024_0002_01": A person in silhouette reaches towards a satellite over Europe on the TiME Lab's curved panoramic screen.
  "20251024_0005_01": A visitor watches a projection of an ICE train passing a noise barrier, with live sound-level readings, on the curved screen.
  OAKd_Screenshot_Timelab_up: "Top-down black-and-white view from the tracking camera: three people standing in the round TiME Lab."
---

Interactive TiME Lab is an ongoing research and development project conducted as part of my work at the Fraunhofer Heinrich Hertz Institute. The project investigates how digital content can be transformed into co-located, multiplayer, interactive experiences through real-time human position and pose tracking.

Using RGB-D cameras and LiDAR sensors, spatial movement data from multiple users is captured, analyzed and streamed over the network to Unity or Unreal Engine as position or pose data. This enables real-time interaction with time-lapse sequences and other temporal media formats inside immersive environments.

I designed and built the tracking pipeline, from the camera and LiDAR capture to the network stream into Unity and Unreal.

The resulting pipeline supports the creation of applications in which users can navigate, explore, and interact with temporal visual data in a spatially coherent manner. The framework is designed for use in large-scale immersive setups such as the TiME Lab, where multiple participants can simultaneously engage with shared digital content.

I also helped organize [TiME Hack](https://timehack26.hacktribe.co/), a 30-participant hackathon in the TiME Lab, where participants used my pipeline to track users and create reactive graphics.

Read more about the [TiME Lab](https://www.hhi.fraunhofer.de/das-fraunhofer-hhi/kooperationen/time-lab.html).   