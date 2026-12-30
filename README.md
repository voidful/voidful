# Eric Lam

**I build speech models for the way people talk in Taiwan.** Sometimes that means switching into English twice in four seconds.

> 做完 **fine-tune**，我還跑了一輪 **ASR** 驗證確認字沒念錯。<br>
> *After fine-tuning, I ran speech recognition to check the pronunciation.*

[![Listen to BlueMagpie-TTS say the sentence above. Four-second MP3 with “fine-tune” and “ASR” highlighted in the waveform.](./assets/bluemagpie.svg)](https://openformosa.com/assets/audio/bluemagpie/zhhard_0476.mp3)

[Listen to BlueMagpie-TTS describe its own test](https://openformosa.com/assets/audio/bluemagpie/zhhard_0476.mp3). [Breeze-ASR-25](https://openformosa.com/blog/2026/06/23/bluemagpie-tts/) got both English terms right. In [another clip](https://openformosa.com/assets/audio/bluemagpie/zhhard_0003.mp3), it heard `LLM` as `LOL and`.

**[Try BlueMagpie V2](https://tts.openformosa.com/)** · **[Transcribe with BlackBear](https://asr.openformosa.com/)**

I lead [OpenFormosa](https://openformosa.com/), where we build [open models](https://github.com/OpenFormosa) for Taiwanese Mandarin and Taigi. I’m a PhD student at **National Taiwan University**, advised by Prof. Hung-yi Lee.

## Under the hood

- **[BlueMagpie-TTS](https://arxiv.org/html/2607.06054v1)** · We replaced VoxCPM2’s text frontend with [Barbet](https://github.com/OpenFormosa/Barbet). On 1,000 sentences, the recognizer transcribed our synthetic speech with a **4.81%** character error rate, down from **6.43%** for VoxCPM2 fine-tuned on the same voice. [ISCSLP 2026 Selected Outstanding Paper](https://iscslp.org/2026/ISCSLP2026_Program_Book.pdf#page=7)
- **[BlackBear Dictation](https://github.com/OpenFormosa/blackbear-dictation)** · I built an [offline app for iPhone and Apple Watch](https://apps.apple.com/us/app/id6844067924). On the watch, the [BlackBear Flash](https://github.com/OpenFormosa/blackbear-flash-asr) encoder runs on the Neural Engine, [640 ms of audio at a time](https://github.com/OpenFormosa/blackbear-dictation/blob/main/WATCH.md).
- **[LLM-Codec](https://github.com/voidful/llm-codec)** · We trained an audio codec to preserve speech while making its tokens easier for a language model to predict. The extra prediction heads run only during training. [Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.1308/)

I also build teaching tools. [Hung-Yi Lee Skill](https://github.com/voidful/hung-yi-lee-skill) draws on lecture transcripts and interviews with my advisor. [Slider](https://github.com/voidful/Slider) turns a paper into a talk you can control from your phone.

[Website](https://eric-lam.com/) · [繁體中文](https://eric-lam.com/zh/) · [CV](https://eric-lam.com/cv.html) · [Google Scholar](https://scholar.google.com/citations?user=yhGRROAAAAAJ) · [Models](https://huggingface.co/OpenFormosa) · [Apps](https://eric-lam.com/#apps) · [Support / 支持](https://voidful.bobaboba.me)

## Daily arXiv word cloud and GitHub activity

I use [Phraseg](https://github.com/voidful/Phraseg) to extract phrases from recent arXiv cs.CL titles and abstracts. A daily [GitHub Action](https://github.com/voidful/voidful/actions/workflows/wordcloud.yml) updates this word cloud.

<p align="center">
  <img src="https://raw.githubusercontent.com/voidful/voidful/word-cloud/wordcloud/wordcloud.png" alt="Frequent phrases in recent computational linguistics papers" width="80%">
</p>

<p align="center">
  <a href="https://gitroll.io/profile/uMQOmTaSIW8T8I9bX4Biv1m5vUY43"><img src="https://gitroll.io/api/badges/profiles/v1/uMQOmTaSIW8T8I9bX4Biv1m5vUY43?theme=light" alt="GitRoll profile" width="30%"></a>
  <img src="https://raw.githubusercontent.com/voidful/github-status/main/generated/status.gif" alt="GitHub activity" width="30%">
  <a href="https://ghfind.com/u/voidful?ref=badge"><img src="https://ghfind.com/api/card/voidful?theme=light" alt="GitHub Roast" width="30%"></a>
</p>

Know a phrase that trips up a speech model? [Send me the sentence](mailto:voidful@eric-lam.com) and how you’d say it.
