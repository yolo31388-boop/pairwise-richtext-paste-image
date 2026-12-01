# pairwise-richtext-paste-image

## 领域

应用开发

## 主题

富文本粘贴图片内嵌与占位

## 说明

图片按本地副本内嵌、占位按失败回滚、样式按白名单归一。

## 目录

- `web/__init__.py`
- `web/pasteimage.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_pasteimage.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
