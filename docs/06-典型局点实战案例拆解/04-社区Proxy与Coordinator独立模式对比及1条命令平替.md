# 深度对比：社区 `proxy` 脚本 vs `Coordinator 独立模式`（源码严分三档 + 1 条命令平替）

> **⚠️ 严分档位红线**：本篇**严格只讲 🟢 `Coordinator Only`（独立网关模式）真正自带的功能**，绝不把全量 Motor 才有的能力（如空闲虚推探活、崩了自动原地重拉、清理 60GB 残留僵尸显存、K8s 自动扩缩与 DP 减卡）混进来！

---

## 1. 先看懂边界：独立版有什么？绝对没有什么？

- **🟢 只敲 1 条默认命令就自带**：
  1. 多进程高并发（Rust 共享内存账本 `libmindie_workload_shm.so`）+ **自带看门守护（Daemon）**，Worker 子进程崩了自动秒拉；
  2. P/D 两段转发（普通 `cpcd` / Layerwise `cdp`，支持 `vLLM` / `SGLang`）+ 动态增删实例 API；
  3. 端口安全隔离（管理口默认锁在 `127.0.0.1`，提供标准 `/liveness` `/readiness`）+ **被动请求失败熔断器**（后端连败 3 次自动摘流止血）；
  4. 原生 Prometheus 指标。
- **🟡 补一份 `--config coordinator.json` 也能开（有额外前提）**：
  - OpenTelemetry 请求级 P/D 分段耗时 Trace；
  - Prefill KV 亲和路由（自动拉起本机 `kv-conductor + Render`；前提：≥2 台 P + 挂模型目录 + P 开启 `--kv-events-config`；暂不支持单端口多 DP 亲和）；
  - 长短请求动态分桶（POC，须 ≥2 个同类实例 + 挂模型目录）；
  - 流式断点 Token 续推（`reschedule_config.enable: true`，须故障后仍有其他健康机可切，且限 vLLM、`n=1`、非工具调用）。
- **❌ 独立版绝对没有（别乱吹！）**：
  - ❌ 没有空闲虚推抓显卡假死、没有崩了自动原地重拉、没有清 60GB 僵尸显存、没有多机统一编排/KV 池化拉起 → 这些必须上 **🟠 全量 Docker 版**；
  - ❌ 没有自动弹性扩缩容、物理坏卡 DP 减卡、引擎快恢、坏机重建 Pod → 这些 **连 Docker 版也没有，仅 🔵 全量 K8s 版有**！

---

## 2. 源码级双向对比（先肯定社区 `proxy` 测试轻便，再比 5 条硬差距）

> **防露怯提醒**：新版 `load_balance_proxy_server_example.py` 单文件免装包（测试期很顺手），也支持 `--workers`、长度估分与首句静态 SHA256 粘性。先客观承认，再指下面 5 条生产短板：

1. **多进程并发底座**：社区脚本多 Worker 靠 Python `BaseManager` 跨进程抢锁；独立模式用 Rust 共享内存无锁账本。
2. **网关自身防崩与熔断**：社区脚本无进程守护，崩了即停服；独立模式自带 `Daemon` 子进程秒拉 + 实例连续失败熔断器。
3. **慢请求排障定位**：社区脚本只能看总耗时、`/health` 返 404；独立模式原生带 Prometheus + OTel 请求级 P/D 分段耗时 Trace。
4. **安全隔离与协议覆盖**：社区脚本把 `/instances/remove`、`/reset_prefix_cache` 无密码裸挂业务口；独立模式三口隔离（管理口默认仅 `127.0.0.1`），一套通吃 `cpcd` / Layerwise `cdp` / `vLLM` / `SGLang`。
5. **未来扩容平滑开启高级调度**：社区脚本亲和只是对首句算死 Hash（不知缓存早被挤掉）；独立模式以后加第 2 台 P 机器补个 JSON 就能切真实存活 KV 块亲和与分桶，不用重搭网关。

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
- **⚠️ 纯开源 `vllm-ascend` 镜像未预装 `motor` 时的防踩坑做法**：
  - `mindie-motor-coord` 不在公网 PyPI 上，切勿联网空敲 `pip install mindie-motor-coord`！
  - **首选（零污染）**：不要进客户跑模型的容器里乱装包，直接在宿主机用 **MindIE-Motor 官方镜像** 起一个**不挂显卡的纯 CPU 小容器**跑上面那 1 条命令即可；或新建独立 `venv` 安装离线 `mindie_motor_coord-*.whl`。

---

## 4. 客户问“自带 proxy 够用了为啥换”时的回复话术（严守独立版边界，直接复制）

```text
社区自带的 load_balance_proxy 在测试阶段跑通功能确实顺手，
但它本身是从测试目录 toy_proxy 演进来的示例脚本，接生产有几个硬伤：
1. 抗压与防崩：默认单进程接单且没守护进程，开多进程也是 Python
   BaseManager 跨进程抢锁；Coordinator 独立模式底层是 Rust 共享内存，
   自带看门守护（Worker 崩了秒拉），跑 24 小时压测稳得多。
2. 排障定位：慢请求时 proxy 只能看总耗时；Coordinator 带 Prometheus
   指标和请求级 Trace，10 秒就能看出到底慢在 P 还是慢在 D。
3. 安全与扩容：proxy 把删实例、清缓存接口无密码裸挂在业务口；
   Coordinator 管理口锁在 127.0.0.1 安全隔离，带失败自动熔断，
   以后加第 2 台 P 机器补份配置就能直接开真实 KV 亲和与分桶。

换它完全不用改你们现有的 vLLM 容器，就是把门口启动 proxy 的 1 条命令
换成 1 条 python3 -m motor.coord 命令。（如果后面想把模型假死自动重启
和清残留显存也托管起来，再切免 K8s 纯 Docker 全量版就行。）
```

---

⬅️ [上一篇：案例二：双机 1P1D 平替 Proxy 与推全量](03-案例二_双机1P1D平替Proxy与推全量Docker版.md) ｜ 🏠 [返回总目录](../../README.md)
