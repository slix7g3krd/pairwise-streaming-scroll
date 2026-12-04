# pairwise-streaming-scroll

## 领域

应用开发

## 主题

流式输出与自动滚动

## 说明

滚动按用户意图、输出按会话绑定、渲染按帧合并。

## 目录

- `ai/__init__.py`
- `ai/streamscroll.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_streamscroll.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
