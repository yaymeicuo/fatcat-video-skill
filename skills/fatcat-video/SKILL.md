---
name: fatcat-video
description: 制作或续做肥波系列大众 AI 视频。适用于工具实测、口播改稿、肥波连续表演、分镜运镜、生成提示词、配音默认 1.2 倍速、字幕剪辑、复盘与案例图集。用户说肥波视频、肥波工坊时也适用。
---

# FatCat｜肥波视频工坊

**先让观众知道今天能拿它做什么，再让肥波带着观众试一遍。** 用户本轮明确指令优先。下面三项是系列默认值，高于旧案例、旧稿、历史工程和示例提示词。不要把上一版交付当成审美认可。

1. **肥波是有意图的猫，不是贴纸。** 入场前先有引起注意的物件或声音线索；出场期间持续完成与场景有关的动作。玩毛球就始终在追、拨、截、再追，直到交给下一镜。整图滑入、呼吸缩放、尾巴摆动、眨眼都不能代替主表演。没有足够姿态就先解决素材问题，不交静态猫冒充动态猫。详见 [references/acting.md](references/acting.md)。
2. **给普通人讲用途、门槛和操作。** 开头给一个熟悉的麻烦或可见结果。回答能帮谁做什么、有没有免费试用、哪里能用、怎么接入、用完怎么看对不对。未公开或查不到就直说，不编造入口、价格、资格或实际效果。科研背景只解释与使用有关的一点。详见 [references/plain-language.md](references/plain-language.md)。
3. **原速人声默认保音高加速到 1.2×，只处理一次。** 原件只读，另存工作母带，按加速后的实测音频重排分镜、字幕、停顿和生成时长。历史作品不自动重做；已经加速的音频不再乘一次。详见 [references/production-review.md](references/production-review.md)。

视觉风格每期可以改动，肥波 IP 本身不变、身份锁定。生成前逐条列清单等确认，不擅自合片或发布。

## 工作顺序

- 先读 [references/project-profile.md](references/project-profile.md) 和 [references/pipeline.md](references/pipeline.md)。定位本轮指定段落、稿件、音频、上一段末镜、已确认素材和工具。只做用户授权阶段，不重新生成已完成段落，不擅自合片、发布或消费积分。
- 选题、改稿或产品演示：读 [references/plain-language.md](references/plain-language.md)。先给可直接念的短稿和事实核对清单；确认的原稿与修改建议分开保存。
- 有角色或物件互动：先读 [references/acting.md](references/acting.md)。涉及分镜、参考片分析或生成：读 [references/story-motion.md](references/story-motion.md) 及 [references/storyboard.md](references/storyboard.md)。分别交代画面、运镜、文字、触发、转场。先文字剧本，再审关键状态和带实际工作配音的连续动作样片。
- 录音、生成、剪辑、验收、归档：读 [references/production-review.md](references/production-review.md)。只有技术验证就写「技术检查」，未看、未听、未核词点分别标明。文件存在不能证明效果成立。

仓库根目录的 docs/、experience/、prompts/、templates/ 是同一套流程的展开版：阶段提示词在 prompts/，空白表格在 templates/，经验沉淀在 experience/。

## 交付前自问

静音看，猫究竟在做什么？盖住关键词，观众还能看出操作和结果吗？普通人看完能说出「我去哪试、需不需要付钱、第一步点什么」或明确知道为什么暂时不能试吗？配音是否只加速了一次、字幕是否按实际版本校准？任何一项答不上，先改对应部分或说明未验证范围。
