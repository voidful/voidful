# Eric Lam · 鍾浩霖

I’m a Ph.D. student at **National Taiwan University**, advised by Prof. Hung-yi Lee. I publish as **Ho-Lam Chung**. I study how models recognize and generate speech, especially when people switch languages mid-sentence.

I lead [OpenFormosa](https://openformosa.com/), where we build open models for Taiwan. I also develop apps like [BlackBear Dictation](https://github.com/OpenFormosa/blackbear-dictation), which runs our speech models offline on iPhone and Apple Watch.

[Website](https://eric-lam.com/) · [繁體中文](https://eric-lam.com/zh/) · [CV](https://eric-lam.com/cv.html) · [Google Scholar](https://scholar.google.com/citations?user=yhGRROAAAAAJ) · [Hugging Face](https://huggingface.co/voidful) · [App Store](https://apps.apple.com/us/developer/ho-lam-chung/id1896483913)

## OpenFormosa

Try these open models with a local place name, a sentence in Taigi, or a handwritten form.

| Model | What to try | Links |
| --- | --- | --- |
| [BlackBear-ASR](https://github.com/OpenFormosa/blackbear-asr) | Transcribe Taiwanese Mandarin or turn spoken Taigi into Traditional Chinese subtitles. | [Demo](https://asr.openformosa.com/) · [Flash](https://github.com/OpenFormosa/blackbear-flash-asr) |
| [BlueMagpie-TTS V2](https://github.com/OpenFormosa/BlueMagpie-TTS-v2) | Read a mixed Mandarin–English sentence aloud, then adjust pronunciation, timing, and emphasis. | [Demo](https://tts.openformosa.com/) · [Weights](https://huggingface.co/OpenFormosa/BlueMagpie-TTS-v2) |
| [SikaDeer-OCR](https://github.com/OpenFormosa/sikadeer-ocr) | Extract text from a form and check the characters where two recognizers disagree. | [Demo](https://ocr.openformosa.com/) · [Flash](https://github.com/OpenFormosa/sikadeer-flash-ocr) |

Explore the [Barbet 1B language model](https://github.com/OpenFormosa/Barbet) and [PangolinTokenizer](https://huggingface.co/OpenFormosa/PangolinTokenizer), or practice Taiwanese with [OpenTaigi](https://github.com/OpenFormosa/OpenTaigi).

## Selected research

- **[BlueMagpie-TTS](https://arxiv.org/abs/2607.06054)** studies how text tokenization affects Taiwanese-accented speech synthesis. [ISCSLP 2026 Selected Outstanding Paper](https://iscslp.org/2026/program) · [Slides](https://eric-lam.com/iscslp/BlueMagpie-TTS_ISCSLP2026_slides.html)
- **[LLM-Codec](https://aclanthology.org/2026.findings-acl.1308/)** trains an audio codec to produce tokens that language models can predict. Findings of ACL 2026 · [Code](https://github.com/voidful/llm-codec)
- **[Listen, Think, Transcribe](https://arxiv.org/abs/2607.05051)** gives a speech recognizer more time to process difficult audio before it produces text. ISCSLP 2026 · [Slides](https://eric-lam.com/iscslp/LatentASR_ISCSLP2026_talk.html)

[All papers and preprints](https://eric-lam.com/cv.html#cv-publications) · [Talks and service](https://eric-lam.com/cv.html#cv-activities)

## Tools and apps

- [Aixlarity](https://github.com/voidful/Aixlarity) gives coding agents separate workspaces so they can develop and review changes before you apply them.
- [Slider](https://github.com/voidful/Slider) turns a paper into a talk with source references, speaker notes, and a phone remote.
- [InkLayer](https://apps.apple.com/us/app/inklayer/id6824608659) puts handwriting, PDFs, and Markdown on one canvas. [SingSpark](https://apps.apple.com/us/app/singspark/id6767637172) gives live pitch feedback as you sing.
- [CultureLog 台灣文化手帳](https://apps.apple.com/us/app/id6839101277) keeps a calendar of books, films, and exhibitions. [PopCube](https://apps.apple.com/us/app/popcube/id6838424091) turns scenes from Taiwan into 3D puzzles.

[All apps by platform](https://eric-lam.com/#apps) · [Browse repositories](https://github.com/voidful?tab=repositories)

<details>
<summary>More open-source projects</summary>

- **Speech and audio** · [Codec-SUPERB](https://github.com/voidful/Codec-SUPERB) · [FDSpeech](https://github.com/voidful/fd-speech) · [STITCH Agent](https://github.com/voidful/stitch-agent)
- **Language models and agents** · [TextRL](https://github.com/voidful/TextRL) · [Awesome ChatGPT Dataset](https://github.com/voidful/awesome-chatgpt-dataset) · [Awesome Agent Dataset](https://github.com/voidful/awesome-agent-dataset) · [Taiwan Agent Bench](https://github.com/voidful/taiwan-agent-bench)
- **Research** · [Hung-Yi Lee Skill](https://github.com/voidful/hung-yi-lee-skill) · [Academic Skills](https://github.com/voidful/academic-skills) · [Alchemist Playbook](https://github.com/voidful/AlchemistPlaybook) · [RefCheck](https://github.com/voidful/RefCheck) · [Daily Paper Scout](https://github.com/voidful/paper-daily)
- **Taiwan data** · [TW Stock News](https://github.com/voidful/tw_news_stocker) · [Taiwan Stock Archive](https://github.com/voidful/tw_stocker) · [Institutional Stocker](https://github.com/voidful/tw-institutional-stocker) · [Taiwan Company Network](https://github.com/voidful/taiwan-company-network)
- **Developer tools and local apps** · [GPU Info API](https://github.com/voidful/gpu-info-api) · [aidev](https://github.com/voidful/aidev) · [DevLEGO](https://github.com/voidful/DevLEGO) · [ShadowSpace](https://github.com/voidful/shadowspace) · [PhotoSpaceGuard](https://github.com/voidful/PhotoSpaceGuard)

</details>

<details>
<summary>Daily arXiv word cloud and GitHub activity</summary>

I use [Phraseg](https://github.com/voidful/Phraseg) to extract phrases from recent arXiv cs.CL titles and abstracts. A daily [GitHub Action](https://github.com/voidful/voidful/actions/workflows/wordcloud.yml) updates this word cloud.

<p align="center">
  <img src="https://raw.githubusercontent.com/voidful/voidful/word-cloud/wordcloud/wordcloud.png" alt="Frequent phrases in recent computational linguistics papers" width="80%">
</p>

<p align="center">
  <a href="https://gitroll.io/profile/uMQOmTaSIW8T8I9bX4Biv1m5vUY43"><img src="https://gitroll.io/api/badges/profiles/v1/uMQOmTaSIW8T8I9bX4Biv1m5vUY43?theme=light" alt="GitRoll profile" width="30%"></a>
  <img src="https://raw.githubusercontent.com/voidful/github-status/main/generated/status.gif" alt="GitHub activity" width="30%">
  <a href="https://ghfind.com/u/voidful?ref=badge"><img src="https://ghfind.com/api/card/voidful?theme=light" alt="GitHub Roast" width="30%"></a>
</p>

</details>

I welcome research and open-source collaborations. [Email me](mailto:voidful@eric-lam.com) · [Support my work / 支持](https://voidful.bobaboba.me)

![Profile views](https://komarev.com/ghpvc/?username=voidful&color=grey)
