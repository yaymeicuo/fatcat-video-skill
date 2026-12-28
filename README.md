# FatCat Video Skill｜肥波视频工坊

一套给大众 AI 讲解视频用的制作流程：先让观众知道今天能拿它做什么，再让肥波带着观众试一遍。

本仓库把一期视频从选题、口播、配音、分镜、生成、剪辑到验收的全部约定写成了文档和可复制的提示词，并附带一个可直接安装的 Agent Skill。适合想用 AI 助手协作做讲解类短视频、又不想每期从零摸索流程的人。

## 用 Skill 简化制作

仓库自带 Skill，装好后对 Agent 说一句「用 fatcat-video 继续肥波视频」即可按全流程推进。

安装（把 Skill 目录复制到你的 Agent 技能目录）：

```bash
git clone https://github.com/yaymeicuo/fatcat-video-skill.git
cp -r fatcat-video-skill/skills/fatcat-video <你的技能目录>/
```

不想装 Skill 也可以：把 `prompts/` 里对应阶段的提示词复制给任意 AI 助手，填上中括号占位即可。

## 跟着做：9 步流程

1. **初始化与环境检查**：确认项目目录、已有素材、工具与账号状态。见 [prompts/01](prompts/01_初始化与环境检查.md)。
2. **建立视觉档案**：锁定本期画风、配色、字体、字幕区和角色动作边界。见 [docs/09](docs/09_视觉档案建立与校验.md)。
3. **口播改稿**：先写用途和免费条件，再补原理。见 [docs/05](docs/05_口播与实测.md)。
4. **录音与配音处理**：原声另存 1.2× 工作母带，测时长、标停顿。见 [docs/06](docs/06_配音与声音.md)。
5. **制作大段表**：按语义分段，每段一句看点。见 [templates/制作大段表](templates/制作大段表.template.md)。
6. **分段开工**：逐段写镜头剧本，先静态样稿、再动态预演。见 [docs/03](docs/03_目录与分段协作.md)。
7. **生图生视频**：逐条清单确认模型、参数和积分后再提交。见 [experience/手动生图生视频](experience/手动生图生视频.md)。
8. **总装验收与封面**：字幕、封面、完整观看检查。见 [docs/04](docs/04_验收与返修.md)。
9. **复盘**：反馈按「原话→镜头→原因→新规则→复验方法」归档。见 [prompts/09](prompts/09_复盘.md)。

完整 SOP 见 [docs/02_制作SOP.md](docs/02_制作SOP.md)，新手从 [docs/01_快速开始.md](docs/01_快速开始.md) 开始。

## 目录说明

| 目录 | 内容 |
|---|---|
| `docs/` | 流程文档：快速开始、SOP、分段协作、验收、口播、配音、工具、来源许可、视觉档案 |
| `experience/` | 经验沉淀：角色表演、视觉叙事、镜头转场、字幕封面、手动生成 |
| `prompts/` | 9 份可直接复制给 Agent 的阶段提示词模板 |
| `templates/` | 视觉档案、大段表、镜头剧本、QA 状态表等空白模板 |
| `skills/fatcat-video/` | 可安装的 Agent Skill 本体 |
| `assets/` | 素材库说明（大文件不进仓库） |
| `AGENTS.md` | 给 Agent 的任务路由表与执行约定 |

## 许可

文档采用 [CC BY 4.0](LICENSE)，代码与脚本采用 [MIT](LICENSE-CODE)。角色形象与个人素材不在授权范围内，见 [docs/08_来源与许可.md](docs/08_来源与许可.md)。

