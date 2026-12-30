⬅️ [上一篇：案例二：双机 1P1D 平替 Proxy 与推全量](03-案例二_双机1P1D平替Proxy与推全量Docker版.md) ｜ 🏠 [返回总目录](../../README.md)

# 04 · 深度对比：社区 `proxy` 示例脚本 vs `Motor Coordinator 独立模式`（含 1 条命令平替）

---

## 1. 先客观承认：社区 `load_balance_proxy_server_example.py` 的 2 个小便利

1. **单 `.py` 文件免装包**：就在 `vllm-ascend/examples/disaggregated_prefill_v1/` 目录下，是从上游测试目录 `toy_proxy_server.py` 演进来的示例脚本，容器里有 `fastapi / uvicorn` 就能直接跑。
2. **基础测试功能已具备**：支持 `--workers` 多进程、按字符串长度粗估的最小堆打分、以及对首条消息 `messages[0]` 做静态 SHA256 会话粘性。**因此在实验室跑 10 分钟功能冒烟测试完全够用，切忌盲目贬低说它“只能单进程随机轮询”。**

---

## 2. 大白话版：换成 `Motor Coordinator 独立模式` 的 4 个直白好处

本质是**把门口单枪匹马的“兼职测试临时工”，免费换成“原厂正规军接待管家”**：

1. **更抗压、崩了能自己复活**：社区脚本很多现场默认只开 `--workers 1` 单进程且无看门人（脚本崩了全站就断），开多进程时靠 Python `BaseManager` 跨进程抢单线程锁；`Coordinator` 底层用 **Rust 共享内存账本** 支持多进程微秒级接单，自带 **`Daemon` 守护进程**（子进程崩了 1 秒内自动重拉）与主备倒换。
2. **慢请求像查快递物流一样看清“到底赖哪台机器”**：压测遇到几十秒慢请求时，社区脚本只知道总耗时；`Coordinator` 原生输出 **Prometheus 指标 + OpenTelemetry 请求级全链路 Trace**，输入请求号 10 秒看清在 P 花了几秒、在 D 花了几秒。
3. **后台跨网段抖动或坏一边时能兜底不断流**：`1P1D` 下社区脚本遇到一边故障重试 3 次直接全站报 503，流式吐字断了直接报错；`Coordinator` 支持**流式断点 Token 续推**，满足门控时还支持**单侧故障自动降级让好机器转单机混部**顶住业务。
4. **缓存亲和看的是“真还活着的块” + 管理接口安全上锁**：社区脚本只对首句话算死 Hash（不知道缓存早被挤没了，也看不见二级内存池），且把 `/instances/remove`、`/reset_prefix_cache` 无密码裸挂在业务口；`Coordinator` 通过 Rust `KV Conductor` 订阅 ZMQ 真实块事件选卡，并将推理口、管理口（默认绑 `127.0.0.1` + API Key）、观测口三网隔离。

---

## 3. “1 条命令”原位平替对照与零污染装法

**原社区测试脚本命令：**
```text
nohup python load_balance_proxy_server_example.py \
  --host 0.0.0.0 --port 8001 \
  --prefiller-hosts 192.0.2.11 \
  --prefiller-ports 8100 \
  --decoder-hosts 192.0.2.12 \
  --decoder-ports 8200 \
  > /opt/dsv4-pd/logs/proxy.log 2>&1 &
```

**原位替换为 `Motor Coordinator 独立模式` 的 1 条命令：**
```text
nohup python3 -m motor.coord \
  --host 0.0.0.0 --port 8001 \
  --prefill '192.0.2.11:8100' \
  --decode '192.0.2.12:8200' \
  > /opt/dsv4-pd/logs/coord.log 2>&1 &
```
- **后续加第 2 台 P 机器**：直接在末尾追加 `--prefill '192.0.2.13:8100'` 即可。
- **⚠️ 纯开源 `vllm-ascend` 镜像未预装 `motor` 时的防踩坑做法**：
  1. **首选（零污染现有容器）**：不要进正在跑模型的容器里乱 `pip install`，直接在宿主机用 **MindIE-Motor 官方镜像** 起一个**不挂显卡的纯 CPU 小容器**跑上面那 1 条命令即可；
  2. **次选（装离线包）**：新建独立 `venv` 安装随版本提供的离线 `mindie_motor_coord-*.whl` 或 `motor-*.whl`（该包不在公网 PyPI 上，切勿联网空敲 `pip install mindie-motor-coord`）。

---

## 4. 客户问“自带 proxy 就够了为啥要换”时的回复话术（直接复制）

```text
社区自带的 load_balance_proxy 脚本在测试阶段跑通功能确实很方便，
但它本身是从测试目录 toy_proxy 演进来的示例代码，上生产有几个明显短板：
1. 容错兜底：1P1D 下坏一台机器 proxy 会直接全站 503，流式断连也会直接报错；
   Coordinator 支持子进程自动守护重拉、流式断点续推，以及满足条件时单侧故障
   自动降级转单机混部兜底。
2. 高并发与亲和：proxy 多进程靠 Python BaseManager 跨进程抢锁，
   亲和只对首句算死 Hash；Coordinator 底层是 Rust 共享内存
   加 ZMQ 真实存活 KV 块前缀树索引。
3. 排障与安全：Coordinator 自带每条请求在 P 和 D 分段耗时的全链路 Trace 与
   Prometheus 指标，并把对外推理端口和实例管理端口做了安全隔离。

而且启动跟 proxy 一样只要 1 条 python3 -m motor.coord 命令，完全不用改你们
现有的 vLLM 容器，属于零改造成本从“测试示例脚本”升级到“生产正式网关”。
```

---

⬅️ [上一篇：案例二：双机 1P1D 平替 Proxy 与推全量](03-案例二_双机1P1D平替Proxy与推全量Docker版.md) ｜ 🏠 [返回总目录](../../README.md)
