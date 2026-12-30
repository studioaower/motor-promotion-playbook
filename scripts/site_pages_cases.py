#!/usr/bin/env python3
"""4 new real-world case-study & comparison chapters (triage, proxy-vs-coord, 8-node MiniMax 4P4D, 2-node DSV4 1P1D)."""
from site_theme import CHECK_SVG, chat_terminal


def get_pages_cases():
    pages = []

    # =========================================================================
    # CASE 01: 什么痛点该推 Motor？什么局点别硬推？（含两台 A2 分水岭）(when-to-pitch/)
    # =========================================================================
    probe_1p1d = (
        "1P1D 这种双机串联架构挺典型的，我想顺便跟你确认三个小细节，好判断需不需要给客户配 Motor：\n"
        "1. 他们现在前面是用社区自带的 toy_proxy / load_balance_proxy 测试脚本串的 1P1D，还是自己写的网关？\n"
        "2. 这套是纯内部测试压测，还是后面要正式接生产业务（或者二期还要往 2P2D / 4P4D 扩）？\n"
        "3. 1P1D 坏任意一台整套服务就全停了，客户目前对进程假死自动恢复、还有 P/D 分段耗时排障有诉求吗？"
    )

    triage_body = f"""
    <div class="eyebrow">Chapter 02 · 痛点甄别与规模分水岭</div>
    <h1>什么痛点该推 Motor？两台 A2 有没有必要上？（含裸吞吐辨析）</h1>
    <p class="lead">
      很多刚接手推广的人第一反应是跟客户说“上 Motor 能提升 Token 吞吐率”——<strong>这是最容易踩坑的误区！</strong>先分清“单卡裸算力吞吐”和“集群达标有效吞吐（Goodput）”，再按机器规模和切分方式精准甄别局点，既不放过黄金大单，也不在零收益局点上白费力气。
    </p>

    <div class="note is-danger">
      <div class="note-title">核心辨析：为什么千万别冲着“单机随机数据的极限裸 tok/s”去推 Motor？</div>
      真正跑矩阵乘法和注意力算子的是底层的 <code>vLLM / SGLang</code> 引擎与 CANN，不是 Motor。如果客户只是拿<strong>单台机器、1 个实例、无重复前缀的纯随机单轮数据</strong>压测极限裸算力 <code>tok/s</code> 打榜，上不上 Motor 跑出来的数字几乎一模一样。<br/>
      <strong>Motor 真正拉高的是：多实例 / 多机集群在满足首字（TTFT）与吐字（TPOT）达标前提下的“有效吞吐（Goodput）”和“生产可用性”！</strong>
    </div>

    <h2 id="five-signals">1. 听到这 5 类客户痛点或诉求，闭眼推 Motor（按买单意愿排序）</h2>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>优先级</th><th>客户现场痛点 / 原话症状</th><th>为什么裸跑 vLLM 搞不定？</th><th>Motor 切入抓手</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="sev-pill is-p0">No.1 最刚需</span></td>
            <td><strong>想上 PD 分离或多机大 EP</strong>（如 4~8 机跑 DeepSeek / Qwen3 / MiniMax），自己写脚本拉起配对太痛苦</td>
            <td>单实例引擎管不了跨多台 P 与 D 的两阶段握手转发和多机 Rank 自动注册分配</td>
            <td><code>deploy.py / docker_deploy.py</code> 一键编排拉起，改两行数字即可调优 P/D 配比，重启自动重注册归队</td>
          </tr>
          <tr>
            <td><span class="sev-pill is-p0">No.2 运维最买账</span></td>
            <td><strong>多机隔三差五“静默假死/掉卡”</strong>，半夜人工爬起来杀残留进程重拉，每次停服二三十分钟</td>
            <td>Web 端口还通但底层显卡算力死锁（假活），普通网关发现不了；杀进程还常留孤儿进程占死显存</td>
            <td><code>空闲虚推秒抓假死摘流</code> + 自动清残留进程容器内原地重启 + 流式断点续推 + 单侧挂死自动转混部兜底</td>
          </tr>
          <tr>
            <td><span class="sev-pill is-p1">No.3 体感提速最明显</span></td>
            <td><strong>多轮 Agent / 代码 / RAG 越聊首字越慢</strong>，或者来几个几万字大单就把所有短问题全堵死</td>
            <td>多实例随机轮询把上一轮刚算好的历史缓存全浪费了；大小请求混排产生严重队头阻塞</td>
            <td><code>KV 亲和路由 + 二级内存池</code>（省重复 Prefill 算力接更多并发，有效吞吐自然上涨）+ <code>长短请求动态分桶</code></td>
          </tr>
          <tr>
            <td><span class="sev-pill is-ok">No.4 终结甩锅</span></td>
            <td><strong>偶发几十秒慢请求</strong>，网关、模型、网络团队翻十几台机器日志互相甩锅，查不出谁慢</td>
            <td>跨机 PD 链路没有统一调用链追踪，只能看到总耗时</td>
            <td>像查快递物流一样的 <code>OpenTelemetry 请求级全链路 Trace</code>，10 秒看清在 P 花几秒、在 D 花几秒</td>
          </tr>
          <tr>
            <td><span class="sev-pill is-purple">No.5 降本诉求</span></td>
            <td><strong>K8s 共享算力池早晚潮汐明显</strong>，想弹性省卡但怕 K8s 原生 HPA 乱扩缩掐断在途长回答</td>
            <td>原生 HPA 分不清该扩 P 还是扩 D，删 Pod 会直接掐断长连接并丢光热缓存</td>
            <td><code>基于 SLO 零先验 P/D 联合扩缩</code> + 双侧在途归零优雅摘流（<code>Drain Gate</code>）+ 缩容热 KV 迁移</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 id="two-a2-triage">2. 实战高频灵魂拷问：“客户只有两台 A2（16 卡），是不是没必要部署 Motor？”</h2>
    <p>
      两台 A2 要不要推，<strong>完全取决于客户把这 16 张卡切成了哪种拓扑</strong>——其中 1 种确实果断放过，另外 2 种找准切入点非常有价值：
    </p>

    <div class="tri-grid">
      <div class="tri-box" style="border-top-color:var(--red)">
        <strong class="tb-title">❌ 切法 A：两台合拼成 1 个混部实例（如合跑 1 个 671B）</strong>
        16 卡凑成唯一 1 个实例，连二选一的余地都没有——亲和选卡、分桶分流、PD 分离、切流兜底<strong>全部 0% 收益</strong>。<br/><br/>
        <strong>策略：</strong>若客户已有启动重启脚本且只是内部用，<strong>果断放过别硬推</strong>，省精力打大局点。
      </div>
      <div class="tri-box" style="border-top-color:var(--green)">
        <strong class="tb-title">✅ 切法 B：拆成 2~4 个独立混部副本（每台跑 1~2 个实例）</strong>
        多轮长文用 Nginx 轮询会丢掉一半历史缓存，且 1 台假死会导致线上 50% 随机报错。<br/><br/>
        <strong>策略：</strong><strong>强烈推荐！</strong>挂纯 CPU <code>Coordinator Only</code> 或纯 Docker 托管，缓存命中翻倍 + 快慢分道 + 坏 1 台秒切好机器不断服。
      </div>
      <div class="tri-box" style="border-top-color:var(--amber)">
        <strong class="tb-title">⭕ 切法 C：拆成 1P + 1D（双机串联单点，最常见分水岭）</strong>
        拿不到“多台 P 挑卡”收益，但有致命软肋：<strong>P 和 D 串联单点，坏任意 1 台整套 16 卡就 100% 瘫痪！</strong><br/><br/>
        <strong>策略：</strong>先发下面 3 问摸底——只要准备上生产、用着社区测试 <code>proxy</code> 或二期要扩 <code>2P2D</code>，立刻切入！
      </div>
    </div>

    <h2 id="probe-1p1d">3. 遇到双机 1P + 1D 局点时：先发这 3 问确认需不需要推（直接复制）</h2>
    {chat_terminal("发给一线接口人摸底双机 1P1D 是否需要上 Motor", probe_1p1d)}
    <div class="note">
      <div class="note-title">怎么根据一线的回复当场拍板？</div>
      • 如果对方回<strong>“只是实验室临时跑个分，终态就 2 台，挂了人工重启无所谓”</strong> 👉 果断不推；<br/>
      • 只要命中<strong>“门口用的社区测试 proxy 脚本”“马上要跑长稳上生产”“怕单边坏卡全停服 / 慢了不好查”“二期准备加 P 机器扩 2P1D / 2P2D”</strong>中任意一条 👉 直接按 <a href="../case-dsv4-1p1d/">Ch 13 · 双机 1P1D 实战全案</a> 推进！
    </div>
    """
    pages.append(("when-to-pitch/", "什么痛点该推 & 双机 A2 分水岭", "home", [
        ("five-signals", "1. 闭眼推 Motor 的 5 大痛点信号"),
        ("two-a2-triage", "2. 两台 A2 的三种切法分水岭"),
        ("probe-1p1d", "3. 双机 1P1D 摸底三问话术"),
    ], triage_body))

    # =========================================================================
    # CASE 02: 社区 Proxy vs Coordinator Only 深度对比 + 1 条命令平替 (proxy-vs-coordinator/)
    # =========================================================================
    cmd_before = (
        "nohup python load_balance_proxy_server_example.py \\\n"
        "  --host 0.0.0.0 \\\n"
        "  --port 8001 \\\n"
        "  --prefiller-hosts 192.0.2.11 \\\n"
        "  --prefiller-ports 8100 \\\n"
        "  --decoder-hosts 192.0.2.12 \\\n"
        "  --decoder-ports 8200 \\\n"
        "  > /opt/dsv4-pd/logs/proxy.log 2>&1 &"
    )
    cmd_after = (
        "nohup python3 -m motor.coord \\\n"
        "  --host 0.0.0.0 \\\n"
        "  --port 8001 \\\n"
        "  --prefill '192.0.2.11:8100' \\\n"
        "  --decode '192.0.2.12:8200' \\\n"
        "  > /opt/dsv4-pd/logs/coord.log 2>&1 &"
    )
    reply_proxy = (
        "社区自带的 load_balance_proxy 脚本在测试阶段跑通功能确实很方便，但它本身是从 vLLM 测试目录的 toy_proxy 演进来的示例代码，一旦接生产流量会有几个明显短板：\n"
        "1. 容错兜底：比如 1P1D 下如果有一台故障，proxy 会直接全站 503，流式输出中途断了也会直接报错；Coordinator Only 支持子进程守护秒级自拉起、流式断点 Token 续推，以及满足条件时单侧故障自动降级让好机器转混部顶上。\n"
        "2. 调度与高并发：proxy 多进程靠 Python BaseManager 跨进程抢锁，亲和也只是对首句话做静态 Hash（不知道缓存是不是早被挤掉了）；Coordinator Only 底层是 Rust 共享内存 + ZMQ 真实存活 KV 块前缀树索引。\n"
        "3. 运维与安全：Coordinator Only 原生带 Prometheus 指标、每条请求的 P/D 分段耗时 Trace，并且把对外推理端口和实例管理端口做了安全隔离。\n\n"
        "而且 Coordinator Only 启动跟 proxy 一样只要 1 条 python3 -m motor.coord 命令，完全不用改你们现有的 vLLM 容器，属于零改造成本从“测试示例脚本”升级到“生产正式网关”。"
    )

    pvc_body = f"""
    <div class="eyebrow">Chapter 11 · 测试示例脚本 vs 原厂生产网关</div>
    <h1>社区自带 proxy 脚本 vs Motor Coordinator 独立模式（含 1 条命令平替）</h1>
    <p class="lead">
      几乎所有自己搭 PD 分离的客户，第一步用的都是 <code>vllm-ascend/examples/</code> 里自带的 <code>load_balance_proxy_server_example.py</code>。搞懂它俩在<strong>大白话层面</strong>和<strong>源码底牌层面</strong>的真实差距，客户一问“我用自带 proxy 跑得好好的，为啥要换你的 Coordinator Only？”，你就能答得滴水不漏。
    </p>

    <h2 id="plain-four">1. 纯大白话版：把门口“兼职测试临时工”换成“原厂正规军管家”的 4 个好处</h2>
    <p>如果不想背任何底层技术词，记住这 4 个任何人一听就懂的直白差异就够了：</p>
    <div class="blind-grid">
      <div class="blind-card">
        <div class="blind-eyebrow">好处 01 · 更抗压、崩了能自己复活</div>
        <h3 class="blind-title">多进程高速接单 + 自带“看门守护进程”</h3>
        <p class="blind-desc">社区测试脚本默认只开 <strong>1 个单进程</strong> 单枪匹马接单，而且没人看管（脚本意外报错退出整套服务就断了）；Coordinator 支持多进程高速接单，自带看门守护进程（<code>Daemon</code>），子进程崩了 1 秒内自动重拉起来，跑 24 小时压测不用人盯。</p>
      </div>
      <div class="blind-card is-silent">
        <div class="blind-eyebrow">好处 02 · 排障不用瞎猜</div>
        <h3 class="blind-title">像查快递物流一样看清“到底赖哪台机器”</h3>
        <p class="blind-desc">高并发出现等 30 多秒的慢请求时，测试脚本只能看到“总共等了 30 秒”，分不清卡在读题机器（P）还是写答案机器（D）；Coordinator 自带请求级物流追踪（<code>Trace</code>），输入请求号 10 秒看清在 P 花几秒、在 D 花几秒。</p>
      </div>
      <div class="blind-card is-fault">
        <div class="blind-eyebrow">好处 03 · 异常兜底不断流</div>
        <h3 class="blind-title">记着已吐出的前半截话，网络抖动尽量兜住</h3>
        <p class="blind-desc">测试脚本遇到一边机器故障直接全站报 503，吐字一半网络抖了用户屏幕直接断流报错；Coordinator 会记着刚吐出的前半截话自动重试或断点续推，满足条件时还能在 <code>1P1D</code> 坏一台时自动切给好机器跑单机混部。</p>
      </div>
      <div class="blind-card is-scale">
        <div class="blind-eyebrow">好处 04 · 安全合规 + 扩容不重搭</div>
        <h3 class="blind-title">危险管理接口上锁，后续加机器直接分流</h3>
        <p class="blind-desc">测试脚本把“踢掉服务器、清空缓存”接口没设密码直接敞开在对外端口上，也没标准 <code>/health</code>（返 404）；Coordinator 把对外端口和管理端口分开上锁，以后加第 2、第 3 台 P 机器直接就能开“大单小单分道排队”。</p>
      </div>
    </div>

    <h2 id="honest-code-table">2. 源码级双向实话对比（先客观承认 proxy 的小便利，再亮五大硬差距）</h2>
    <div class="note">
      <div class="note-title">防露怯提醒：千万别跟客户瞎贬低说“社区 proxy 只能单进程纯随机轮询”！</div>
      我们在 <code>vllm-ascend</code> 源码里核实过：新版 <code>load_balance_proxy_server_example.py</code> 只有一个 <code>.py</code> 单文件免装包（实验室 10 分钟跑通冒烟测试很顺手），且已支持 <code>--workers</code> 参数、按字符串长度估算的 <code>heapq</code> 负载打分、以及对首句 <code>messages[0]</code> 做静态 SHA256 粘性。<strong>先肯定它在测试期的轻便，再点出下面 5 条生产短板，客户会立刻觉得你是真懂行的专家。</strong>
    </div>

    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>对比维度</th><th>社区 <code>load_balance_proxy</code> 示例脚本</th><th>Motor <code>Coordinator Only</code> 独立模式</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. 1P1D 单侧故障兜底与流式续推</strong></td>
            <td>一边挂掉重试 3 次后<strong>全站直接抛 503 停服</strong>；流式吐字中断直接报错（仅在后端主动返回 <code>stop_reason==recomputed</code> 时重发）。</td>
            <td>支持 <strong><code>PD 自动降级转混部</code></strong>（坏一边秒切好机器单机混部不归零）、网络异常<strong>流式断点 Token 续推</strong>、<code>Daemon</code> 子进程守护与主备倒换。</td>
          </tr>
          <tr>
            <td><strong>2. 多进程并发同步底座</strong></td>
            <td>多 Worker 靠 Python 标准库 <code>BaseManager</code> 跨进程走 Socket 抢单线程全局锁改 <code>heapq</code>，高并发 IPC 锁开销大。</td>
            <td>底层采用 <strong>Rust 共享内存负载账本（<code>libmindie_workload_shm.so</code>）</strong> + 可选 Rust <code>vllm-rs</code> 分词，微秒级无中心锁瓶颈。</td>
          </tr>
          <tr>
            <td><strong>3. 多 P 缓存亲和准确度</strong></td>
            <td>仅对 <code>messages[0]</code> 首句算静态 SHA256 死绑某台 P：<strong>不知道缓存早被挤没了，也看不见跨会话共享长文档与二级内存池</strong>。</td>
            <td>内置 Rust <strong><code>KV Conductor</code></strong>，订阅 ZMQ 真实块增删事件建全局前缀树，按<strong>此刻真实存活的连续命中块 + 负载</strong>加权选卡，支持动态分桶。</td>
          </tr>
          <tr>
            <td><strong>4. 可观测与慢请求排障</strong></td>
            <td>仅终端文本日志与 <code>/healthcheck</code>（<code>/health</code> 返 404），无 Prometheus 指标，无调用链 Trace。</td>
            <td>原生输出 <strong>Prometheus 三层聚合指标</strong> + <strong>OpenTelemetry 请求级 P/D 分段耗时 Trace</strong> + 标准 <code>/liveness</code>、<code>/readiness</code>。</td>
          </tr>
          <tr>
            <td><strong>5. 生产安全与协议覆盖</strong></td>
            <td><code>/instances/add</code>、<code>/remove</code>、<code>/reset_prefix_cache</code> 无鉴权裸挂在公网推理端口；普通与 Layerwise 需换不同脚本。</td>
            <td><strong>推理口 / 管理口（默认绑 <code>127.0.0.1</code> + API Key + TLS）/ 观测口三端口物理隔离</strong>；一套程序统管 <code>cpcd</code>、Layerwise <code>cdp</code> 及 OpenAI / Anthropic 接口。</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 id="one-cmd">3. “那 1 条命令”怎么原位平替？（对照看一秒就懂）</h2>
    <div class="log-pair">
      <div class="log-case is-bad">
        {chat_terminal("替换前 · 客户原来跑社区测试脚本的命令", cmd_before)}
      </div>
      <div class="log-case is-good">
        {chat_terminal("替换后 · 停掉旧脚本，原位换成 Coordinator 独立模式的那 1 条命令", cmd_after)}
        <div class="lc-explain"><strong>无缝衔接：</strong>日志打印 <code>Coordinator ready with 2 registered instances</code> 即就绪；外部客户端访问的 IP、端口（<code>8001</code>）和请求体一个字都不用改！后续加第 2 台 P 机器只需追加一个 <code>--prefill '192.0.2.13:8100'</code>。</div>
      </div>
    </div>

    <div class="note is-warn">
      <div class="note-title">落地必看防踩坑：客户用纯开源 vllm-ascend 镜像时没预装 motor 怎么办？</div>
      纯开源社区镜像（如 <code>quay.io/ascend/vllm-ascend:v0.23.0rc1</code>）默认没有预装 <code>motor</code> 包，且该包不在公网 PyPI 上（不能直接联网空敲 <code>pip install mindie-motor-coord</code>）。最稳妥的两种给法：<br/>
      1. <strong>最省心零污染做法（强烈推荐）：</strong>完全不要进客户正在跑模型的容器里乱装包！直接在宿主机（或旁边任意机器）用 <strong>MindIE-Motor 官方镜像</strong> 起一个<strong>不挂显卡的纯 CPU 小容器</strong>（<code>docker run -d --net=host ...</code>），在里面直接执行上面那 1 条 <code>python3 -m motor.coord ...</code> 命令即可。<br/>
      2. <strong>离线 whl 安装做法：</strong>单独建一个 Python 虚拟环境（<code>venv</code>），把我们随版本提供的离线安装包（<code>mindie_motor_coord-*.whl</code> 或 <code>motor-*.whl</code>）装进去再执行。
    </div>

    <h2 id="reply-script">4. 客户反问“自带 proxy 就够了为啥要换”时的标准回复（一键复制）</h2>
    {chat_terminal("正面回答“为什么从社区 proxy 升级到 Coordinator Only”", reply_proxy)}
    """
    pages.append(("proxy-vs-coordinator/", "对比社区 Proxy 与 1 条命令平替", "case", [
        ("plain-four", "1. 大白话版 4 个直白好处"),
        ("honest-code-table", "2. 源码级双向对比表"),
        ("one-cmd", "3. 那 1 条平替命令与零污染装法"),
        ("reply-script", "4. 客户反问时的标准回复话术"),
    ], pvc_body))

    # =========================================================================
    # CASE 03: 案例一 · 8 机 4P4D 跑 MiniMax-M2.5-w8a8 零基础客户全案 (case-minimax-4p4d/)
    # =========================================================================
    mm_wechat = (
        "简单介绍一下：MindIE-Motor 是昇腾原厂开源的推理服务化调度与高可用组件。它不替换你们现有的 vLLM 引擎，而是架在你们这 8 台服务器（4P + 4D）前面做统一管控和智能派单。\n\n"
        "针对你们目前 8 机跑 MiniMax-M2.5 的 4P4D 架构，它主要帮咱们解决三件实际的事：\n"
        "1. 把 4 台 P 和 4 台 D 管成一个整体：多轮 Agent / 长代码请求自动派给有历史缓存的 P 节点省重复计算，并把长短请求分流防堵车；\n"
        "2. 8 台机器高可用兜底：任何 1 台 P 或 D 出现进程崩溃或显卡假死，秒级自动摘流切给另外 3 台继续顶住业务，后台自动原地恢复，不用人工盯盘；\n"
        "3. 慢请求白盒排障：每条请求落到了哪台 P、哪台 D、各耗时多少毫秒一眼能查到，调 4P4D 配比和查毛刺都省事很多。\n\n"
        "它对原生 vLLM 零侵入（就算现场没装 K8s，也能只起一个纯 CPU 的轻量调度进程挂上去先试效果）。你们如果感兴趣，我们可以配合拿现场环境跑一组真实请求对比看看？"
    )
    mm_oral = (
        "看咱们这次规划的是 8 台机器跑 MiniMax-M2.5-w8a8 的 4P + 4D PD 分离架构，其实刚好是 MindIE-Motor 最对口的场景。\n\n"
        "您可以把原生的 vLLM 理解成单台机器上干活的引擎，而 Motor 是昇腾开源、专门架在多台 vLLM 上面的“集群调度管家”——我们不改引擎内核，主要帮您把这分散的 8 台机器拧成一个生产级服务：\n"
        "第一是调度，MiniMax-M2.5 跑多轮工具调用或长上下文时，4 台 P 如果随机轮询会浪费四分之三的历史缓存，Motor 能做 KV 亲和选卡和长短请求分流，把首字响应压下来；\n"
        "第二是容错，8 台机器难免遇到单台卡死或假活，Motor 能自动探测假死秒级切给剩下 3 台保业务不断，并自动原地重拉；\n"
        "第三是好运维，一键就能调整 4P4D 的实例配比，每条请求在 P 和 D 各花多少时间也全有链路记录。\n\n"
        "如果咱们现网底座不想大动，也可以先用纯 CPU 的轻量模式挂在现有 vLLM 前面小范围试一下实际收益。"
    )

    case1_body = f"""
    <div class="eyebrow">Chapter 12 · 实战案例一（8 机多实例黄金局点）</div>
    <h1>8 机 4*1P + 4*1D 跑 MiniMax-M2.5-w8a8（零基础客户切入全案）</h1>
    <p class="lead">
      当客户用 8 台机器部署 <code>4*1P + 4*1D</code> 跑 <code>MiniMax-M2.5-w8a8</code> 且之前完全不了解 Motor 时——<strong>这是教科书级的 Motor 黄金目标局点！</strong>下面把模型参数底牌、EP 计算、客户必踩的 5 个痛点以及给零基础客户的两版极简介绍一次备齐。
    </p>

    <div class="metrics-row">
      <div class="metric-cell">
        <div class="metric-label">模型架构与参数</div>
        <div class="metric-value">229B MoE</div>
        <div class="metric-sub">全 62 层 MoE · 每 Token 激活约 10B</div>
      </div>
      <div class="metric-cell">
        <div class="metric-label">路由专家规模</div>
        <div class="metric-value">256 选 8</div>
        <div class="metric-sub">GQA (48Q/8KV) · 原生 ~200K 上下文</div>
      </div>
      <div class="metric-cell">
        <div class="metric-label">W8A8 权重体积</div>
        <div class="metric-value">~230 GB</div>
        <div class="metric-sub">单台 A2(512G) 或 A3(1T) 均可独立装下</div>
      </div>
      <div class="metric-cell">
        <div class="metric-label">单实例 EP 并行度</div>
        <div class="metric-value">EP8 / EP16</div>
        <div class="metric-sub">A2 单机 EP=8 · A3 单机(16 Die) EP=16</div>
      </div>
    </div>

    <h2 id="model-specs">1. 先吃透技术底牌：为什么是 w8a8？在 4*1P + 4*1D 下是多少 EP？</h2>
    <ul>
      <li><strong>为什么客户用 <code>w8a8</code> 版本？</strong> 原版权重为 Block-wise FP8（约 230 GB），昇腾 A2 / A3 硬件不支持原生直接跑 Block-wise FP8（仅 A5/950 原生支持），若转成 BF16 会膨胀到 ~458 GB 单机装不下；量化为 <code>w8a8</code>（约 230 GB）后，<strong>单台服务器就能完整装下 1 个实例并留出充足 KV 显存</strong>。</li>
      <li><strong><code>4*1P + 4*1D</code>（共 8 台机器）是多少 EP？</strong> 8 台机器跑 4 个 P 实例 + 4 个 D 实例，说明<strong>每台机器独立跑 1 个单机实例（属于“单机内 EP + 多实例水平扩展”）</strong>。在 <code>vllm-ascend</code> 开启 <code>--enable-expert-parallel</code> 后，<code>EP = DP × TP</code>：
        <ul>
          <li>若为 <strong>8 台 Atlas 800I A2（8 卡/机）</strong>：单实例 <strong><code>EP = 8</code></strong>（常见 <code>DP1+TP8+EP8</code> 或 <code>DP2+TP4+EP8</code>，每卡分 32 个专家）；</li>
          <li>若为 <strong>8 台 Atlas 800I A3（16 Die/机）</strong>：单实例 <strong><code>EP = 16</code></strong>（官方典配常用 <code>DP4+TP4+EP16</code>，每 Die 分 16 个专家）。</li>
        </ul>
      </li>
    </ul>

    <div class="note">
      <div class="note-title">交流时随口提醒客户的 3 个引擎级避坑彩蛋（瞬间立住原厂专家威信）</div>
      在昇腾跑 <code>MiniMax-M2.5-w8a8</code> 开启 EP 时，可顺手提醒对方核对：① 量化指定 <code>--quantization ascend</code>；② 新版 <code>vllm-ascend</code> 图模式下需显式设环境变量 <code>HCCL_OP_EXPANSION_MODE=AIV</code>，且开 EP 建议配 <code>VLLM_ASCEND_ENABLE_FLASHCOMM1=1</code> 防止通信流错位乱码；③ M2.5 强依赖原生交错思考与工具调用，解析器需配对 <code>--tool-call-parser minimax_m2</code> 和 <code>--reasoning-parser minimax_m2_append_think</code>。
    </div>

    <h2 id="five-pains">2. 这个客户在 8 机 4P4D 上最可能遇到哪 5 个问题？Motor 怎么解？</h2>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>8 机 4P4D 跑 MiniMax-M2.5 必踩痛点</th><th>裸跑原生引擎的后果</th><th>Motor 对应的直接解法</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. <code>4P × 4D</code> 跨 8 机编排繁琐，且 1:1 配比未必最优</strong></td>
            <td>手写脚本管 8 台机器极易配错；M2.5 常有长 <code>&lt;think&gt;</code> 思维链（D 重）或长代码输入（P 重），想改 <code>3P5D</code> / <code>5P3D</code> 很折腾</td>
            <td><code>user_config.json</code> 统一编排 8 机，改两行实例数字即可快速实测 <code>4P4D / 3P5D / 5P3D</code> 最优吞吐配比。</td>
          </tr>
          <tr>
            <td><strong>2. 多轮 Coding Agent 缓存散落 4 台 P，命中率掉到 1/4</strong></td>
            <td>M2.5 核心场景是多轮工具调用与代码辅助；4 台 P 随机轮询导致每轮落到不同机器重算几十 K 上文，越聊首字越慢</td>
            <td><strong><code>KV 亲和路由</code> +（可选）二级共享池</strong>：把同一多轮会话精准派给有热缓存且不忙的那台 P 省掉重复 Prefill。</td>
          </tr>
          <tr>
            <td><strong>3. 4 个超长代码仓请求把 4 台 P 同时堵死</strong></td>
            <td>同时来 4 条 100K+ 扫描任务刚好一人占满一台 P，后面所有短提问全跟着干等十几秒</td>
            <td><strong><code>长短请求动态分桶</code></strong>：按计算代价隔离超长重任务与短请求，保短请求快回。</td>
          </tr>
          <tr>
            <td><strong>4. 8 台里任意 1 台“静默假死”，线上出现 25% 随机报错</strong></td>
            <td>单台底层通信卡死但端口还通，简易转发继续往黑洞送 1/4 流量，只能人工排查重拉</td>
            <td><strong><code>空闲虚推抓假死秒摘流</code></strong>（靠剩余 3 台无感兜底，报错归零）+ 容器内自动原地重拉 + 流式断点续推。</td>
          </tr>
          <tr>
            <td><strong>5. 跨 8 台机器出现慢请求，根本查不出是谁慢</strong></td>
            <td>请求随机经过 <code>4 台 P 之一 → KV 传输 → 4 台 D 之一</code>，出了毛刺要登 8 台机器捞日志对齐</td>
            <td><strong><code>OpenTelemetry 请求级全链路 Trace</code></strong>：输入请求 ID 10 秒看清落到哪台 P、哪台 D、各花多少毫秒。</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 id="intro-scripts">3. 客户一点也不了解 Motor：两版极简大白话介绍（直接复制）</h2>
    <p>客户零基础时，不背内部组件架构图，直接扣住他手头这 8 台 <code>4P + 4D</code> 讲三件实事：</p>
    {chat_terminal("版本 1 · 微信 / 群消息初次发送版（简短 3 段，零基础秒懂）", mm_wechat)}
    {chat_terminal("版本 2 · 开会口头 1 分钟开场白版（自然交流口吻）", mm_oral)}
    """
    pages.append(("case-minimax-4p4d/", "案例一：8 机 4P4D 跑 MiniMax", "case", [
        ("model-specs", "1. M2.5 参数、W8A8 与 EP 计算"),
        ("five-pains", "2. 8 机 4P4D 五大痛点对标"),
        ("intro-scripts", "3. 零基础客户两版简短介绍"),
    ], case1_body))

    # =========================================================================
    # CASE 04: 案例二 · 双机裸 Docker A2 1P1D 跑 DSV4-Flash 全案 (case-dsv4-1p1d/)
    # =========================================================================
    fallback_quote = (
        "两台 A2 跑 1P1D 如果裸跑社区脚本，坏任意 1 张卡整套 16 卡服务就 100% 停摆了；上了 Motor 之后有两层兜底：\n"
        "1. 如果是进程卡死或软故障，Motor 会虚推检出后在容器内原地重启引擎，一两分钟自动恢复回 1P1D；\n"
        "2. 就算某台机器真物理坏死 1 张卡起不来了，按规范开启 Motor 的 PD 自动降级混部开关后，调度器会秒级把流量全切给另一台完好的 8 卡机器自动转成单机混部继续顶住（流式输出还能断点续推），业务最多降点并发吞吐，绝不会 100% 断服。\n"
        "（注：如果跑的是多 DP 切分且显存充裕的中小模型并开启减卡策略，坏卡那台机器还能做 DP 级减卡继续跑；如果是占满 8 卡的大模型，就靠完好那台机器自动转混部兜底等换卡。）"
    )
    pitch_coord_plain = (
        "看了你们那份双机 1P1D 部署文档，两台机器的模型参数已经调得很扎实了。\n\n"
        "不过我看你们门口转发请求用的还是社区例子里自带的那个单进程测试脚本（proxy），接下来你们要跑 64 并发的 24 小时稳定性压测和正式上线，这个测试脚本有两个挺大的隐患：一是单进程高并发容易卡，而且没守护进程，万一脚本崩了整套服务就断了；二是压测遇到几十秒的慢请求时，它看不出到底慢在 P 节点还是 D 节点，管理接口也没做安全隔离。\n\n"
        "你们完全不用改现在调好的 P 和 D 启动脚本，只需要用 1 条命令把门口那个测试 proxy 换成我们原厂正式的 Motor Coordinator 独立模式就行：自带多进程守护防崩、每条请求在 P 和 D 各花多少时间的追踪定位、以及管理端口安全隔离；而且看你们文档提到后面可能要加 P 节点扩容，到时候多节点的长短请求分流也能直接开起来用，不用再重搭网关。要不要发个包给你们平替试一下？"
    )
    pitch_full_docker = (
        "看了你们那份双机 1P1D 文档，模型参数已经调得很成熟了，不过看到文档里提到两个后续上生产很头疼的点：一是现在用的还是早期测试镜像 + 社区单进程测试 proxy 脚本，没进程守护也没法查每条请求在 P 和 D 各花多少时间；二是进程退出后经常残留孤儿进程占死 60GB 显存，半夜如果机器卡死还得人工上去查进程强杀重拉。\n\n"
        "其实你们现场不用装 K8s，直接用我们官方的 MindIE-Motor 纯 Docker 模式就能把整套服务全量托管起来：\n"
        "1. 你们刚调好的那些模型和并行参数完全保留（我们有现成工具直接转成一份统一配置，不用手工维护三套脚本怕配不一致）；\n"
        "2. 每台机器会多一个自动看护进程，平时自动探测显卡是不是假死，一旦模型崩了会自动清干净残留显存进程并原地重启拉活，跑 24 小时压测和上线都不用人盯着；\n"
        "3. 门口的转发也会升级成多进程正式网关（支持双机主备），哪条请求慢在 P 还是慢在 D 一眼就能查出来，后面你们加 P 机器扩容也直接支持长短请求分流。\n\n"
        "如果你们这几天急着先跑压测，可以先用 1 条命令单独换门口的 Coordinator 试效果；准备定版上线时，我们直接配合你们用纯 Docker 模式一键切成全量 Motor 托管，你看咱们按哪个节奏对一下？"
    )

    case2_body = f"""
    <div class="eyebrow">Chapter 13 · 实战案例二（双机裸 Docker 局点）</div>
    <h1>双机裸 Docker A2 跑 1P1D（坏 1 张卡两层兜底 &amp; 两步走推全量纯 Docker 版）</h1>
    <p class="lead">
      <strong>典型对手盘画像：</strong>客户只有 2 台 Atlas 800I A2（无 K8s，宿主机直接 <code>docker run --net=host</code>），已经自己写好 <code>run_prefill.sh</code> + <code>run_decode.sh</code> 调通了 <code>DeepSeek-V4-Flash W8A8</code> 的 <code>1P1D</code>，门口挂着社区单进程 <code>load_balance_proxy</code> 脚本，马上要跑 64 并发 24 小时上线压测。<strong>面对这种“参数已经调通了”的客户，怎么不踩雷、说大白话把他从测试脚本一步步推上全量 Motor？</strong>
    </p>

    <h2 id="three-traps">1. 先避开 3 个必死雷区（千万别吹错方向撞枪口！）</h2>
    <div class="tri-grid">
      <div class="tri-box" style="border-top-color:var(--red)">
        <strong class="tb-title">🚫 雷区 1：别在单台 P + 早期 v0.23 下吹“算得更快 / 前缀降 TTFT 30%”</strong>
        他只有 1 台读题机（P）没得挑，且早期 <code>v0.23</code> 纯 Mooncake 下 P 作为 producer 不保留跨请求缓存（他自己实测共享前缀 TTFT 反而更慢）。<br/><strong>正解：</strong>不吹“算更快”，专打<strong>“跑 24 小时压测更稳、慢请求可查、故障能自动兜底、以后加 P 机器免重搭”</strong>！
      </div>
      <div class="tri-box" style="border-top-color:var(--red)">
        <strong class="tb-title">🚫 雷区 2：千万别一上来逼 2 台裸 Docker 物理机重装 K8s</strong>
        现场直接 <code>docker run</code> 跑得好好的，让他搭 K8s + MindCluster 必被拒。<br/><strong>正解：</strong>直接推免 K8s 的 <strong><code>Coordinator 独立模式</code></strong> 或免 K8s 的 <strong><code>全量 Motor 纯 Docker 模式</code></strong>！
      </div>
      <div class="tri-box" style="border-top-color:var(--red)">
        <strong class="tb-title">🚫 雷区 3：别不看配置盲吹“D 已开 recompute 时能直接零修改互转混部”</strong>
        很多高阶 D 脚本开了 <code>recompute_scheduler_enable: true</code> 或不同 MTP 参数，Motor 源码门控会自动关闭混部降级，开启前必须核对下面第 2 节的 3 个条件。
      </div>
    </div>

    <h2 id="single-card-fault">2. 客户必考题：“双机 1P1D 万一坏掉 1 张卡，Motor 有兜底吗？”（源码级两层实话）</h2>
    <p>
      在没有第 3 台备用机器的 <code>1P + 1D</code> 下，裸跑社区脚本只要坏任意 1 张卡导致一边停摆，整套 16 卡服务就会 <strong>100% 瘫痪报 503</strong>。Motor 源码提供了两层真实兜底（务必分清边界讲，既显硬核又不挖坑）：
    </p>

    <div class="card-grid">
      <div class="doc-card" style="cursor:default;border-color:var(--teal-bd);background:var(--teal-bg)">
        <div>
          <div class="dc-kicker" style="color:var(--teal)">第一层兜底（最核心保命）· 跨机自动降级转单机混部</div>
          <div class="dc-title">坏了一台？另一台完好 8 卡机器秒级自动包揽 Prefill + Decode</div>
          <p class="dc-desc" style="color:var(--ink-2)">
            • <strong>D 机器坏卡挂掉：</strong>无需重启 P，Coordinator 秒级自动把请求降级为单机混部（<code>pd_to_hybrid</code>）交给完好的 8 卡 P 机器独立跑完（流式请求还支持断点续推），修好后自动切回 <code>1P1D</code>；<br/>
            • <strong>P 机器坏卡挂掉：</strong>新版同样支持降级到完好的 D 机器跑混部（<code>decode_co_location</code>）。<br/>
            • <strong>⚠️ 源码 3 个硬门控（必核）：</strong>① 显式配 <code>enable_pd_separation_fallback_to_hybrid: true</code>（模板常默认 <code>false</code>）；② P/D 均不能开 <code>pp_size &gt; 1</code>，且 D 不能开冲突的 <code>recompute_scheduler_enable: true</code>；③ D 的 <code>max-num-batched-tokens</code> 需留足算 Prefill 的余量。
          </p>
        </div>
      </div>

      <div class="doc-card" style="cursor:default;border-color:var(--amber-bd);background:var(--amber-bg)">
        <div>
          <div class="dc-kicker" style="color:var(--amber)">第二层兜底（故障机本机）· 剩 7 张好卡能不能继续跑？</div>
          <div class="dc-title">严格区分“软故障原地重拉”与“硬掉卡 DP 减卡数学限制”</div>
          <p class="dc-desc" style="color:var(--ink-2)">
            • <strong>软故障 / 进程卡死（卡没物理死透）：</strong>全量 Motor 自动执行原地快恢（&lt;1 分钟）或容器内 <code>EngineRelaunch</code> 原地重启进程（&lt;2 分钟），拉活后 8 卡重新组回 <code>1P1D</code>；<br/>
            • <strong>真物理死掉 1 张卡（物理只剩 7 张卡）：</strong>Motor 的 <code>DP Scale-Down</code> 是按 <code>DP Rank</code> 整组摘除（<strong>不能把 <code>TP8</code> 变成 <code>TP7</code></strong>，注意力头数整除不了 7）：<br/>
            &nbsp;&nbsp;— 284B/230B 大模型占满 8 卡显存时，剩 7 卡装不下，本机起不来，靠左边“第一层另一台好机器转混部”兜底等换卡；<br/>
            &nbsp;&nbsp;— 多 DP 且显存充裕的中小模型（如 <code>DP8+TP1</code> / <code>DP4+TP2</code>）开启 <code>enable_dp_scale_down</code> 才可踢掉坏 DP 继续跑。
          </p>
        </div>
      </div>
    </div>

    {chat_terminal("跟一线或客户解释“双机 1P1D 坏 1 张卡怎么兜底”的稳妥原话", fallback_quote)}

    <h2 id="full-motor-docker">3. 终极目标：还能不能推“全量 Motor”？怎么大白话讲清它的好处？</h2>
    <p>
      <strong>完全能推全量 Motor！全量 Motor 并不等于必须装 K8s——它原生就有“免 K8s 纯 Docker 模式”（<code>docker_deploy.py</code>）。</strong>用一句大白话就能让客户听懂“只挂独立 Coordinator”和“上全量纯 Docker 版 Motor”的区别：
    </p>
    <ul>
      <li><strong>只装独立 Coordinator</strong>：相当于<strong>只在门口换了个靠谱的正式接待员</strong>，但后厨那两台机器要是死机了、残留进程卡死显存了，接待员管不着，还得人自己登机器敲命令重启。</li>
      <li><strong>上全量 Motor（纯 Docker 版）</strong>：除了门口的正式接待员，还在每台机器里派驻了<strong>“贴身护工（<code>NodeManager</code>）” + “总控管家（<code>Controller</code>）”</strong>，比独立模式多出 3 个直击他痛点的硬好处：
        <ol>
          <li><strong>机器假死或崩溃自动拉活</strong>：贴身护工空闲时自动发微测试题验显卡真活，发现 HCCL 假死或崩溃自动在容器内重启模型，24 小时压测和上线不用人通宵盯盘；</li>
          <li><strong>自动清干净残留僵尸显存进程</strong>：客户自己文档里最头疼“杀主进程后残留 <code>VLLMWorker_DP</code> 孤儿进程占死 60GB/卡显存，得人工循环 <code>npu-smi</code> 查 PID <code>kill -9</code>”；贴身护工成组监管进程，重启前自动彻底清场，绝不卡显存；</li>
          <li><strong>一套配置统管双机 + 双机主备 + 新版典配平滑演进</strong>：可用自带的 <code>vllm_to_motor.py</code> 把他调好的参数一键转成一份统一配置（不怕手改 P/D/Proxy 三套脚本漏改对齐报错），支持两台宿主机做控制面主备，后续升级正式版镜像还能直接复用 Motor 仓内现成的 A2 256K 官方典配。</li>
        </ol>
      </li>
    </ul>

    <h2 id="two-step-scripts">4. 胜率最高的“两步走”大白话沟通话术（直接复制）</h2>
    <p>客户刚辛苦调通两个 <code>.sh</code> 脚本，别一上来否定他的心血。给他<strong>“眼下急压测 1 条命令换门口 Coordinator” + “定版上线切纯 Docker 全量 Motor”</strong>两个台阶，顺水推舟：</p>
    {chat_terminal("话术 A · 大白话版：先推 1 条命令平替门口测试 proxy（最易松口进门）", pitch_coord_plain)}
    {chat_terminal("话术 B · 大白话版：两步走直接推“全量 Motor（免 K8s 纯 Docker 模式）”", pitch_full_docker)}
    """
    pages.append(("case-dsv4-1p1d/", "案例二：双机 1P1D 平替与推全量", "case", [
        ("three-traps", "1. 绝不能踩的 3 个推销雷区"),
        ("single-card-fault", "2. 坏 1 张卡的两层兜底源码真相"),
        ("full-motor-docker", "3. 大白话讲清全量纯 Docker 版好处"),
        ("two-step-scripts", "4. 两步走推全量的大白话话术"),
    ], case2_body))

    return pages
