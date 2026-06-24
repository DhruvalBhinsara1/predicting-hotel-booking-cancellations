# Predicting Hotel Booking Cancellations

A PyTorch neural network that predicts whether a hotel reservation will be
cancelled before arrival, trained on **40,060 real resort-hotel bookings**.

The project is a small end-to-end machine-learning case study: import and
inspect the data, clean and engineer features, train a binary classifier,
and evaluate it with metrics that hold up under class imbalance.

Built as the capstone for Codecademy's **PyTorch for Classification** course
([certificate](certificate/PyTorch-for-Classification-Codecademy.pdf) ·
completed June 25, 2026 · verification `55725DA3-E`).

## Case study

The full write-up, designed as a LinkedIn carousel
([download PDF](carousel/dist/Hotel-Cancellations-Carousel.pdf)):

| | |
|:--:|:--:|
| <img src="carousel/dist/png/slide-1.png" width="420"> | <img src="carousel/dist/png/slide-2.png" width="420"> |
| <img src="carousel/dist/png/slide-3.png" width="420"> | <img src="carousel/dist/png/slide-4.png" width="420"> |
| <img src="carousel/dist/png/slide-5.png" width="420"> | <img src="carousel/dist/png/slide-6.png" width="420"> |
| <img src="carousel/dist/png/slide-7.png" width="420"> | <img src="carousel/dist/png/slide-8.png" width="420"> |
| <img src="carousel/dist/png/slide-9.png" width="420"> | |

## Results

| Metric | Value |
|---|---|
| Test accuracy | 83.9% |
| Precision (cancellation) | 72% |
| Recall (cancellation) | 68% |
| Baseline (always predict "kept") | 72.2% |

The headline finding: clean data, thoughtful feature engineering, and honest
evaluation moved accuracy far more than a deeper network would have. A compact
two-layer model on well-prepared features (65 → 36 → 18 → 1) already clears 84%.

## The model

```
Raw bookings (31 cols)
  → preprocessing (drop leaks, encode categoricals, 80/20 split)
  → engineered features (65 inputs)
  → neural network (Linear-ReLU ×2 → Sigmoid)
  → P(cancel) ∈ [0, 1]
```

A subtle but important step: the `reservation_status` column leaks the target
and is dropped before training to keep evaluation honest.

## Repository structure

```
.
├── Predicting Hotel Booking Cancellations.ipynb   # the analysis & model
├── datasets/
│   └── resort_hotel_bookings.csv                  # source data (Kaggle subset)
├── certificate/
│   └── PyTorch-for-Classification-Codecademy.pdf  # course completion certificate
└── carousel/                                       # LinkedIn case-study carousel
    ├── build.py        # generates the 9 slide HTML files + all.html
    ├── render.sh       # renders HTML → PNG + combined PDF (headless Chrome)
    ├── style.css       # Anthropic-inspired editorial design system
    ├── fonts.css       # self-contained, base64-embedded web fonts
    ├── build/          # generated HTML (git-ignored; rebuild with build.py)
    └── dist/           # deliverables
        ├── Hotel-Cancellations-Carousel.pdf
        └── png/slide-1.png … slide-9.png
```

## Reproducing

Run the notebook with Jupyter:

```bash
jupyter lab "Predicting Hotel Booking Cancellations.ipynb"
```

Rebuild the carousel (requires Python 3 and Google Chrome):

```bash
cd carousel
python3 build.py     # writes build/*.html
./render.sh          # writes dist/png/*.png and dist/*.pdf
```

## Data

`datasets/resort_hotel_bookings.csv` is a subset of the public
[Hotel Booking Demand dataset](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
(40,060 rows, 31 columns). Built with PyTorch and scikit-learn.
