<!-- ODL_QUALITY_V2 -->

# Origin Data Lab · Technical Field Note #34

**ODL Two Hands In View Detector vs Checked**

[![GitHub](https://img.shields.io/badge/GitHub-Open-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/origin-data-lab/two-hands-in-view-automatic-count-misses-second-hand-egocentric) [![Hugging Face](https://img.shields.io/badge/Hugging_Face-Open-FFD21E?style=for-the-badge&logo=huggingface&logoColor=white)](https://huggingface.co/datasets/origin-data-lab/two-hands-in-view-automatic-count-misses-second-hand-egocentric) [![Kaggle](https://img.shields.io/badge/Kaggle-Open-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/origindatalab/odl-two-hands-in-view-detector-vs-checked) [![Technical Note](https://img.shields.io/badge/Technical_Note-Open-0B1220?style=for-the-badge&logo=read-the-docs&logoColor=white)](https://origindatalab.io/technical-field-notes/two-hands-in-view-automatic-count-misses-second-hand-egocentric.html)

[English technical note](https://origindatalab.io/technical-field-notes/two-hands-in-view-automatic-count-misses-second-hand-egocentric.html) | [Korean technical note](https://origindatalab.io/ko/technical-field-notes/two-hands-in-view-automatic-count-misses-second-hand-egocentric.html)

---

# ODL Field Note #34 — Two hands in view, detector vs checked
```bash
pip install pandas numpy
# put qc_per_second_15days.csv (Field Note #30), qc_per_second_days22-25.csv (Field Note #32) and manual_review_96_seconds.csv in ./data
python3 analysis/fn34_analyze.py
```
Included: daily automatic two-hand share, the 96-second by-eye review and the corrected estimate. Images and raw recordings are not distributed.
Licence: Creative Commons Attribution 4.0 International (CC BY 4.0) for derived data and figures; MIT for code.

<!-- ODL_ENTITY_V1 -->
## About Origin Data Lab

**Origin Data Lab** (origindatalab.io, OriginDataLab Co., Ltd.) is a real-world data collection company based in **Yangyang, Gangwon State, South Korea**. We plan and run egocentric, stereo+IMU and field video capture for physical AI and robotics teams, with documented QA such as the measurements in this dataset. Not affiliated with "Origin Lab" (game data) or "OriginLab" (Origin/OriginPro software).

- **[Request sample data](https://origindatalab.io/contact.html?topic=sample&note=fn34&utm_source=github&utm_medium=referral&utm_campaign=field-notes)**: stereo+IMU or phone+IMU egocentric capture
- **[Custom data collection](https://origindatalab.io/data-services.html?utm_source=github&utm_medium=referral)**: field capture in South Korea and Bangladesh
- **[All technical field notes](https://origindatalab.io/technical-field-notes/?utm_source=github&utm_medium=referral)**

## Visual evidence

Figures are taken from the released technical-note package. Interpret with the original methods and limitations.

### Figure 1

![Bar chart of the automatic two-hand share of usable seconds per day, 44.5 to 48.2 percent on all nine days, with a dashed line at about 90 percent for the checked value](figures/fn34_auto_two_hands_by_day.png)

*Share of usable seconds the detector counted as two hands, per day.*

### Figure 2

![Stacked bars of 96 reviewed seconds: 47 of 48 seconds counted as two hands show both hands; 40 of 48 seconds counted as one hand also show both hands](figures/fn34_manual_review.png)

*What 96 reviewed seconds actually show.*

### Figure 3

![Horizontal bars of usable hours with both hands in view over 9 bare-hand days: automatic count 4.4 of 9.5 hours (47%), checked by eye 8.5 of 9.5 hours (90%)](figures/fn34_two_hands_auto_vs_checked.png)

*Usable hours with both hands in view, automatic vs checked (bar: 90% range).*


---

## Explore Origin Data Lab

[![GitHub](https://img.shields.io/badge/GitHub-Open-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/origin-data-lab/two-hands-in-view-automatic-count-misses-second-hand-egocentric) [![Hugging Face](https://img.shields.io/badge/Hugging_Face-Open-FFD21E?style=for-the-badge&logo=huggingface&logoColor=white)](https://huggingface.co/datasets/origin-data-lab/two-hands-in-view-automatic-count-misses-second-hand-egocentric) [![Kaggle](https://img.shields.io/badge/Kaggle-Open-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/origindatalab/odl-two-hands-in-view-detector-vs-checked) [![Technical Note](https://img.shields.io/badge/Technical_Note-Open-0B1220?style=for-the-badge&logo=read-the-docs&logoColor=white)](https://origindatalab.io/technical-field-notes/two-hands-in-view-automatic-count-misses-second-hand-egocentric.html)

[Official Website](https://origindatalab.io/) | [Technical Field Notes](https://origindatalab.io/technical-field-notes/) | [English Note](https://origindatalab.io/technical-field-notes/two-hands-in-view-automatic-count-misses-second-hand-egocentric.html) | [Korean Note](https://origindatalab.io/ko/technical-field-notes/two-hands-in-view-automatic-count-misses-second-hand-egocentric.html)

[GitHub](https://github.com/origin-data-lab/two-hands-in-view-automatic-count-misses-second-hand-egocentric) | [Hugging Face](https://huggingface.co/datasets/origin-data-lab/two-hands-in-view-automatic-count-misses-second-hand-egocentric) | [Kaggle Dataset](https://www.kaggle.com/datasets/origindatalab/odl-two-hands-in-view-detector-vs-checked) | [Kaggle Notebook](https://www.kaggle.com/code/origindatalab/odl-two-hands-in-view-detector-vs-checked-notebook)
