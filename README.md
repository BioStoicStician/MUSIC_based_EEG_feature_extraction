# M.Sc. Thesis — MUSIC-Based Feature Extraction & Neural Information Processing for Multichannel EEG Emotion Recognition

> **Status: Archived / Not Maintained (2021)**
> This repository contains the MATLAB and Python codebase from my **2021** M.Sc. thesis work on multichannel EEG emotion recognition. It is preserved strictly for archival and research reference and is no longer actively maintained.

## Project Report & Documentation

- **Full Project Report:** [`project_report.pdf`](project_report.pdf)
- **Original Repository Appendix (with execution logs):** [`ms_repo_doc.pdf`](ms_repo_doc.pdf)

---

## Associated Peer-Reviewed Publications

If you reference or build upon this work, please cite the following publications:

1. **Journal Article (*Bioengineering*, 2023):**
   Hossain, S. A., Rahman, M. A., Chakrabarty, A., Rashid, M. A., Kuwana, A., & Kobayashi, H. (2023). *Emotional State Classification from MUSIC-Based Features of Multichannel EEG Signals*. **Bioengineering**, 10(1), 99.
   - **Link:** https://www.mdpi.com/2306-5354/10/1/99
   - **DOI:** https://doi.org/10.3390/bioengineering10010099

2. **Conference Paper (*IEEE SPIN*, 2021):**
   Hossain, M. S. A., Rahman, M. A., Chakrabarty, A., Rashid, M. A., Kuwana, A., & Kobayashi, H. (2021). *MUSIC Model based Neural Information Processing for Emotion Recognition from Multichannel EEG Signal*. **2021 8th International Conference on Signal Processing and Integrated Networks (SPIN)**, IEEE.
   - **Link:** https://ieeexplore.ieee.org/abstract/document/9565974
   - **DOI:** https://doi.org/10.1109/SPIN52536.2021.9565974

<details>
<summary>BibTeX Citations</summary>

```bibtex
@article{hossain2023emotional,
  title={Emotional State Classification from MUSIC-Based Features of Multichannel EEG Signals},
  author={Hossain, Sakib Abrar and Rahman, Md. Asadur and Chakrabarty, Amitabha and Rashid, Mohd Abdur and Kuwana, Anna and Kobayashi, Haruo},
  journal={Bioengineering},
  volume={10},
  number={1},
  pages={99},
  year={2023},
  publisher={MDPI},
  doi={10.3390/bioengineering10010099}
}

@inproceedings{hossain2021music,
  title={MUSIC Model based Neural Information Processing for Emotion Recognition from Multichannel EEG Signal},
  author={Hossain, Md. Sakib Abrar and Rahman, Md. Asadur and Chakrabarty, Amitabha and Rashid, Mohd Abdur and Kuwana, Anna and Kobayashi, Haruo},
  booktitle={2021 8th International Conference on Signal Processing and Integrated Networks (SPIN)},
  year={2021},
  organization={IEEE},
  doi={10.1109/SPIN52536.2021.9565974}
}
```

</details>

---

## Module 1: EEG Feature Extraction Pipeline (MATLAB)

Located in [`Transformations_matlab_codes/`](Transformations_matlab_codes/).

The **MUSIC (Multiple Signal Classification)**–based feature extraction module is developed in MATLAB using a modular architecture that can be adapted to any multichannel EEG dataset (supports **62-channel**, **32-channel**, and **16-channel** EEG recordings).

### Scripts & Architecture

There are **7 MATLAB Live Scripts (`.mlx`)**, each encapsulating reusable processing stages:

- **`transform_dataset.mlx`** *(Main entry script)* — Navigates the full dataset directory hierarchy and orchestrates subject-level transformations.
- **`transform_subject.mlx`** & **`transform_directory.mlx`** — Iterate across subject folders and emotion-class directories (require minor path updates to match local dataset structure).
- **`transform_validation.mlx`**, **`validate_one_file.mlx`**, **`test_transform_directory.mlx`**, and **`micro_module.mlx`** — Modular single-trial preprocessing, validation, channel selection, filtering, PCA reduction, and spectral estimation routines.

**Processing Workflow:**
1. **Channel Selection & Filtering:** Relevant EEG channels are selected *prior* to FIR/IIR filtering to minimize computation overhead on overlapping windows and higher filter orders.
2. **Regional PCA Dimensionality Reduction:** Selected channels across five cortical regions (**Prefrontal**, **Frontal**, **Central**, **Parietal**, and **Occipital**) are compressed via Principal Component Analysis (PCA).
3. **Spectral Feature Extraction:** Computes both **parametric MUSIC** and **non-parametric Welch** spectral estimates.

### Output

- Transforms each `62 × N` multichannel EEG trial into **`5 × 124`**-dimensional parametric MUSIC and non-parametric Welch spectrum feature matrices.
- Generates an Excel metadata log tracking computation time for each filtering, Welch, and MUSIC estimation step (see sample logs in `ms_repo_doc.pdf`, Figures 7.1 & 7.2).

### Targeted Dataset

- Built for the **SEED** emotion-recognition EEG dataset: **675 trials** across **3 emotional states** (*Negative*, *Neutral*, *Positive*) from **15 subjects**, recorded with a **62-electrode** EEG headset.

---

## Module 2: Python Automation, Feature Packaging & 3D EEG Visualization

Located in [`python_automation_tasks_and_plots/`](python_automation_tasks_and_plots/).

### Purpose & Findings

Visualizing multichannel EEG trials (`62 × N`) prior to modeling provides critical diagnostic insights into signal quality:
- **3D contour plots** of SEED trials revealed corrupted/overshooting channels exceeding typical EEG microvolt ranges—predominantly in **occipital** bands and distinct from eye-blink artifacts—directly informing the preprocessing and channel-selection methodology.

### Key Components & Scripts

- **`Project_Reader/`** — Modular file/directory readers (`dir_class_script.py`, `file_class_script.py`, `file_class_extended_script.py`, `read_full_dir.py`), batch copy/organization (`copy_paste_files.py`), and feature/label extraction (`extracat_feature_label_from_dataset.py`, `main.py`).
- **`music_7_data/`** & **`augmented_data_1_14/`** — Feature/label packaging, PCA generation (`gen_pca.py`), and train/test splitting (`train_test_split_pca.py`).
- Supports generating spectrum 3D contour plots, feature-space parallel coordinate plots, swarm plots, and 3D PCA plots across subjects and directories.

### Required Python Libraries (2021 Environment)

- `matplotlib` (`mpl_toolkits.mplot3d`), `seaborn`, `scipy` (`scipy.io`), `numpy`, `pandas`, `scikit-learn`, and standard library `os`.

---

## Author

**Sakib Abrar Hossain** — [biostoicstician.github.io](https://biostoicstician.github.io/) · [ORCID 0000-0002-5000-761X](https://orcid.org/0000-0002-5000-761X)
