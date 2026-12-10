<a href="https://profesor47.github.io/portfolio/">
  <img src="assets/header.svg" width="100%" alt="P M Arjun Krishna, M.Tech Artificial Intelligence, Amrita Vishwa Vidyapeetham">
</a>

<p align="center">
  <a href="https://profesor47.github.io/portfolio/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-profesor47.github.io-0d1117?style=for-the-badge&logo=githubpages&logoColor=white"></a>
  <a href="mailto:arjunkrishnapm777@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-arjunkrishnapm777%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white"></a>
  <a href="https://aie25017-website.vercel.app/"><img alt="ImpactFormer project page" src="https://img.shields.io/badge/ImpactFormer-project%20page-0ea5e9?style=for-the-badge&logo=vercel&logoColor=white"></a>
</p>

I am an M.Tech student in Artificial Intelligence at Amrita Vishwa Vidyapeetham, Coimbatore, with a B.Tech in Computer Science and Engineering from the same university. My research predicts sound events from silent video: when each impact happens, how loud it is and how long it rings, so that generated Foley audio lands on the right frame. Alongside it, I build perception systems for small robots and deep-learning applications that run end to end, from the training notebook to the web dashboard.

```python
class Profesor47:
    name       = "P M Arjun Krishna"
    degree     = "M.Tech, Artificial Intelligence (2025 – present)"
    university = "Amrita Vishwa Vidyapeetham, Coimbatore"
    research   = ["video-to-audio generation", "sound event detection", "computer vision"]
    building   = ["robot perception on Raspberry Pi", "RL for navigation", "LLM agents", "deepfake detection"]
    currently  = "ImpactFormer: timing every hit in a silent video"
    open_to    = "research internships and ML / computer-vision engineering roles"
```

## Featured research

<a href="https://github.com/Profesor47/ImpactFormer">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/featured-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/featured-light.svg">
    <img src="assets/featured-light.svg" width="100%" alt="ImpactFormer: onset F1 at 25 ms of 0.647, against 0.388 for the released Video-Foley model">
  </picture>
</a>

<p align="center">
  <a href="https://github.com/Profesor47/ImpactFormer"><b>Code</b></a> ·
  <a href="https://aie25017-website.vercel.app/">Project page</a> ·
  <a href="https://aie25017-website.vercel.app/#demo">Listening demo</a> ·
  <a href="https://github.com/Profesor47/ImpactFormer/releases/tag/v1.0">Model v1.0</a> ·
  <a href="https://github.com/Profesor47/ImpactFormer/tree/main/reports">Analysis reports</a>
</p>

ImpactFormer fuses three frozen video encoders (Synchformer, DINOv2 and frame differences) at the true frame timestamps and predicts an explicit list of sound events. A differentiable renderer converts those events into the loudness envelope that conditions Video-Foley's audio generator, which is left unchanged. On the Greatest Hits test set it raises onset F1 at 25 ms from 0.388 to 0.647 with six times fewer parameters, and because each hit is a separate event, one sound can be deleted, moved or lengthened before the audio is generated again.

## Machine learning studies

Nine self-contained studies across deep learning, generative models, language models, reinforcement learning, probabilistic robotics, trustworthy ML, LLM agents, data science and experimentation. Each repository has runnable code, tests in CI, results measured by that code and a write-up of what the numbers show.

<p align="center">
  <a href="https://github.com/Profesor47/label-efficient-vision"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/label-efficient-vision-dark.svg"><img src="assets/cards/label-efficient-vision-light.svg" width="49%" alt="Label-efficient vision: DINOv2 linear probe reaches 90.7 percent on CIFAR-10 with 10 labels per class"></picture></a>
  <a href="https://github.com/Profesor47/ppo-robot-navigation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/ppo-robot-navigation-dark.svg"><img src="assets/cards/ppo-robot-navigation-light.svg" width="49%" alt="PPO robot navigation: 83.6 percent success in dense unseen worlds"></picture></a>
  <a href="https://github.com/Profesor47/data-analyst-agent"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/data-analyst-agent-dark.svg"><img src="assets/cards/data-analyst-agent-light.svg" width="49%" alt="Data analyst agent built on the Claude API with sandboxed tools and a graded evaluation set"></picture></a>
  <a href="https://github.com/Profesor47/co2-forecasting"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/co2-forecasting-dark.svg"><img src="assets/cards/co2-forecasting-light.svg" width="49%" alt="CO2 forecasting: Kalman gap filling and rolling-origin backtest, SARIMA MASE 0.51"></picture></a>
  <a href="https://github.com/Profesor47/python-code-gpt"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/python-code-gpt-dark.svg"><img src="assets/cards/python-code-gpt-light.svg" width="49%" alt="Python Code GPT: a GPT and tokenizer from scratch reaching 1.23 bits per byte on held-out Python"></picture></a>
  <a href="https://github.com/Profesor47/robot-state-estimation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/robot-state-estimation-dark.svg"><img src="assets/cards/robot-state-estimation-light.svg" width="49%" alt="Robot state estimation: EKF, UKF and particle filters compared over 100 Monte Carlo runs"></picture></a>
  <a href="https://github.com/Profesor47/reliable-vision"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/reliable-vision-dark.svg"><img src="assets/cards/reliable-vision-light.svg" width="49%" alt="Reliable vision: calibration, conformal prediction sets and unseen-class detection"></picture></a>
  <a href="https://github.com/Profesor47/ab-testing-statistics"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/ab-testing-statistics-dark.svg"><img src="assets/cards/ab-testing-statistics-light.svg" width="49%" alt="A/B testing statistics: daily peeking raises false positives from 5 to 27 percent"></picture></a>
  <a href="https://github.com/Profesor47/diffusion-from-scratch"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/diffusion-from-scratch-dark.svg"><img src="assets/cards/diffusion-from-scratch-light.svg" width="49%" alt="Diffusion from scratch: class-conditional DDPM on MNIST reaching FID 6.0, against 7.5 for real digits"></picture></a>
</p>

## Projects

<p align="center">
  <a href="https://github.com/Profesor47/autonomous-surveillance-robot"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/autonomous-surveillance-robot-dark.svg"><img src="assets/cards/autonomous-surveillance-robot-light.svg" width="49%" alt="Autonomous Surveillance Robot"></picture></a>
  <a href="https://github.com/Profesor47/guardzilla"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/guardzilla-dark.svg"><img src="assets/cards/guardzilla-light.svg" width="49%" alt="GUARDZILLA"></picture></a>
  <a href="https://github.com/Profesor47/Deepfake_detection-RNN-LSTM-GRU"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/Deepfake_detection-RNN-LSTM-GRU-dark.svg"><img src="assets/cards/Deepfake_detection-RNN-LSTM-GRU-light.svg" width="49%" alt="Temporal deepfake detection with RNN, LSTM and GRU"></picture></a>
  <a href="https://github.com/Profesor47/Deepfake_AE-GAN"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/Deepfake_AE-GAN-dark.svg"><img src="assets/cards/Deepfake_AE-GAN-light.svg" width="49%" alt="Autoencoder and DCGAN on CelebA"></picture></a>
  <a href="https://github.com/Profesor47/happytrip-bus-booking"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/happytrip-bus-booking-dark.svg"><img src="assets/cards/happytrip-bus-booking-light.svg" width="49%" alt="HappyTrip bus booking system"></picture></a>
  <a href="https://github.com/Profesor47/chess-android"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/chess-android-dark.svg"><img src="assets/cards/chess-android-light.svg" width="49%" alt="Chess Master for Android"></picture></a>
  <a href="https://github.com/Profesor47/flamApp_submission"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/flamApp_submission-dark.svg"><img src="assets/cards/flamApp_submission-light.svg" width="49%" alt="Parametric curve fitting"></picture></a>
  <a href="https://github.com/Profesor47/portfolio"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/portfolio-dark.svg"><img src="assets/cards/portfolio-light.svg" width="49%" alt="Portfolio website"></picture></a>
</p>

## Tech stack

| Area | Tools |
|---|---|
| **Languages** | ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black) ![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white) |
| **Deep learning** | ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white) ![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white) ![Keras](https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white) ![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black) |
| **Vision and audio** | ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white) ![YOLO](https://img.shields.io/badge/YOLOv8-111F68?style=for-the-badge&logo=yolo&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logoColor=white) |
| **Backend and web** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white) ![Spring Boot](https://img.shields.io/badge/Spring%20Boot-6DB33F?style=for-the-badge&logo=springboot&logoColor=white) ![Angular](https://img.shields.io/badge/Angular-DD0031?style=for-the-badge&logo=angular&logoColor=white) ![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB) ![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white) ![Tailwind CSS](https://img.shields.io/badge/Tailwind-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white) |
| **Data and tools** | ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white) ![Kaggle](https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black) |
| **Hardware and platforms** | ![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-A22846?style=for-the-badge&logo=raspberrypi&logoColor=white) ![Android](https://img.shields.io/badge/Android-3DDC84?style=for-the-badge&logo=android&logoColor=white) ![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white) ![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-222222?style=for-the-badge&logo=githubpages&logoColor=white) |

## Publications

| Year | Title | Topic |
|---|---|---|
| 2025 | **Feature Fusion: Enhancing Middle Ear Infection Diagnosis with ViT** | vision transformers, medical imaging |
| 2025 | **Real Time Diagnosis of Middle Ear Infections using Raspberry Pi & ViT** | edge deployment of a ViT classifier |

## Experience and education

| When | Role | Where |
|---|---|---|
| 2025 – present | **M.Tech, Artificial Intelligence** | Amrita Vishwa Vidyapeetham, Coimbatore |
| 2021 – 2025 | **B.Tech, Computer Science and Engineering** (CGPA 8.64) | Amrita Vishwa Vidyapeetham, Kollam |
| Aug – Oct 2023 | **Research Intern**: built a dataset of Android APK permissions to separate risky applications from goodware | Digital University of Kerala |

<details>
<summary><b>Earlier machine-learning projects</b></summary>
<br>

| Project | Method |
|---|---|
| Ear infection classification (AOM, CSOM, otitis externa, tympanosclerosis) | Vision Transformer with data augmentation on 900+ otoscopic images |
| Brain tumour classification | convolutional neural network |
| Malware detection | random forest on extracted application features |
| Insurance fraud detection | AdaBoost with random-forest base learners |

</details>

<p align="center">
  <img src="assets/footer.svg" width="100%" alt="">
</p>

<p align="center"><sub>The banner and project cards are SVG files generated by <a href="tools/build_assets.py"><code>tools/build_assets.py</code></a>. The waveform shows the loudness envelope that ImpactFormer predicts.</sub></p>
