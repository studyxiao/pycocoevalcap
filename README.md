# pycocoevalcap

一个保持既有评测行为的 `pycocoevalcap` 变体，供项目通过 `uv` 进行统一管理和构建。

## 与原版的区别

相对原版 `pycocoevalcap`，这个仓库保留了以下差异：

- `COCOEvalCap.evaluate()` 默认走 `Tokenize.tokenize(...)`，而不是 `PTBTokenizer()`
- `COCOEvalCap.evaluate()` 默认不启用 `Meteor`
- `COCOEvalCap.evaluate()` 默认不启用 `Spice`
- 默认评分链路只保留 `Bleu`、`Rouge`、`Cider`
- 包内保留 `meteor`、`spice`、`tokenizer` 所需的 jar 和数据文件，兼容既有导入路径与资源布局

除此之外，模块路径和调用方式尽量保持兼容。

## 使用 uv

初始化开发环境：

```bash
uv sync
```

说明：

- `uv sync` 会安装这个包的最小运行依赖，目前只包含 `numpy`
- 如果你要运行仓库里的 `example/coco_eval_example.py`，还需要额外安装 `pycocotools`

构建 wheel / sdist：

```bash
uv build
```

本地安装：

```bash
uv pip install --system --no-deps .
```

作为 Git 仓库依赖安装：

```bash
uv pip install --system --no-deps git+ssh://git@github.com/studyxiao/pycocoevalcap.git
```

如果用于可复现构建，建议固定 tag 或 commit SHA。
