# Lupin

Lupin is an AI search-and-rescue system that turns live drone video into alerts, helping search teams find a missing person faster. The first scenario is a **missing walker on open moorland, in daylight, in an area under 2 km²**.

> **Status:** early development. The detector is not yet validated for real searches.

## How it works

```
Self-built drone (camera + GPS)  →  live video + telemetry  →  PC: person detection  →  operator confirms on a map with coordinates
```

1. The drone flies a search pattern and streams video and its position.
2. The detector flags possible people in the live feed.
3. The operator confirms or rejects each alert. Confirmed sightings are pinned on a map with coordinates.
4. Every mission and operator decision is logged.

For the first demo, detection runs on the ground PC. Running it on the drone is the next target.

## Repository layout

| Folder | What it holds | Status |
| --- | --- | --- |
| `ground-station/` | Mission logger, and later the live map | Active |
| `vision/` | Frame grabber, person detector, live detector and training script | Active |
| `hardware/` | Drone and sensor integration | Planned |
| `sim/` | Simulated search missions (ArduPilot SITL, proposed) | Planned |
| `comms/` | Video and telemetry link to the ground station | Planned |
| `docs/` | Notes and write-ups | Planned |

## Getting started

Runs on Windows with [uv](https://docs.astral.sh/uv/), which installs Python 3.13 and every dependency listed in `pyproject.toml`, including the CUDA build of PyTorch. From the repo root:

```
uv sync
```

The detector and training script need an NVIDIA GPU. Run each script with `uv run` from its folder, as shown below.

### Person detector (RF-DETR Small)

Run the frame grabber first, then:

```
cd vision
uv run python detector.py
```

It uses the fine-tuned model in `vision/runs/sard_v1/checkpoint_best_total.pth` (train it first, see below). Boxed images are saved to `vision/detections/` and results to `vision/detections.csv`.

Known issues (being fixed):
- the person class id is hard-coded;
- the confidence threshold is fixed at 0.5;
- frames are read unsorted.

### Live detector

Runs the fine-tuned model on a video file or a live feed and shows boxes and FPS in a window. Set `VIDEO` in `vision/live_detector.py` to a file name, or to `0` for a webcam, then:

```
cd vision
uv run python live_detector.py
```

Press `q` to quit. The alert threshold is 0.65.

### Training on SARD

`vision/train.py` fine-tunes RF-DETR Small on the SARD search-and-rescue dataset (Roboflow `sard_yolo` v9, one class: person). Put the dataset in `vision/datasets/sard` (`train`, `valid`, `test`), then:

```
cd vision
uv run python train.py
```

It trains for 20 epochs at 512 px and saves checkpoints to `vision/runs/sard_v1/`. One epoch takes about an hour on an RTX 5050. To continue an interrupted run, uncomment the `resume` line.

### Mission logger

```
cd ground-station
uv run python mission_logger.py
```

Missions are saved to `missions.csv` in the same folder.

### Frame grabber

Put a drone video named `drone.mp4` in `vision/`, then:

```
cd vision
uv run python frame_grabber.py
```

It saves one frame per second of video into `vision/frames/`.

## Roadmap

- [x] **v0.1** Mission logger: add, view and total missions, saved to CSV
- [x] **v0.2** Frame grabber: extract one frame per second from drone footage (OpenCV)
- [x] **v0.3** Person detection on extracted frames (RF-DETR Small)
- [ ] **v0.4** Detector fine-tuned on SARD (done) and measured on the test split (precision, recall, speed)
- [ ] **v0.5** Live video from the self-built drone to the PC, with telemetry
- [ ] **v0.6** Live detection with operator confirmation and map coordinates
- [ ] **v0.7** Simulated search mission (ArduPilot SITL, proposed)
- [ ] **v0.8** First demo: search pattern, alert, operator confirms on a map
- [ ] **v0.9** Security review of the detector and the link
- [ ] **v1.0** Detection running on the drone

## Progress log

| Version | Date | What changed |
| --- | --- | --- |
| v0.4 (in progress) | 10 Dec 2026 | Fine-tuned RF-DETR Small on SARD for 20 epochs (validation: precision 0.93, recall 0.83, mAP50 0.89); detector uses the trained model; live detector for video files and webcam |
| v0.3 | 7 Dec 2026 | Person detector: RF-DETR Small (Apache 2.0) on extracted frames, saves boxed images and results to CSV |
| v0.2 | 4 Dec 2026 | Frame grabber: reads drone footage with OpenCV and saves one frame per second, adapting to the video's FPS |
| v0.1 | 30 Nov 2026 | Mission logger with CSV saving, input validation and error handling |

## Data and credits

- Footage, frames, datasets, model files and mission data stay local and are never committed (see `.gitignore`).
- **SARD dataset:** Search and Rescue image dataset for person detection (IEEE DataPort, DOI 10.21227/ahxm-k331), licensed CC BY. A copy via Roboflow (sard_yolo v9) is CC BY 4.0.
- **RF-DETR** by Roboflow, Apache 2.0.

## Flying

- Real-world flying uses a self-built drone and follows UK CAA rules for privately built drones: the Open category, subcategory A3, with a Flyer ID and an Operator ID.

## Licence

MIT. See [LICENSE](LICENSE). The dataset and model credits above have their own licences.