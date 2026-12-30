#!/usr/bin/env python3
"""Pages 01-04: Conversational, plain-language, strictly tier-separated Motor promotion playbook."""
from site_theme import (
    T_DOCKER,
    T_K8S,
    T_NO,
    T_SOLO,
    T_SOLO_CFG,
    chat_terminal,
    verdict_box,
)


def get_pages_a():
    pages = []

    # =========================================================================
    # PAGE 01: 首页 · 30 秒看懂全景 + 一张表分清三档 (/)
    # =========================================================================
    p1_body = f"""
    <div class="eyebrow">01 · 30 秒看懂全貌（先分清三档，绝不混！）</div>
    <h1>MindIE-Motor 推广大白话实战手册</h1>
    <p class="lead">
      这版彻底砍掉了绕口的长篇大论，改成<strong>直接聊天一样的“先给结论 + 大白话拆解 + 严格分清三档功能”</strong>。跟客户开口前，先花 30 秒记住下面这句比喻和一张表，就绝对不会把“独立版”和“全量版”混在一起吹错。
    </p>

    {verdict_box(
        "一句话看懂 Motor 三种装法（厨房比喻，秒懂！）",
        "显卡是灶台，vLLM / SGLang 是炒菜的厨师——Motor 不换厨师，只负责给客户配“前厅和后厨的管理团队”，按需分三档装：",
        f"1. {T_SOLO} <strong>Coordinator Only（独立模式）</strong>：只在门口换一个靠谱的<strong>正式接待员</strong>（纯 CPU 1 条命令），不管后厨机器死活；<br/>"
        f"2. {T_DOCKER} <strong>全量 Motor（纯 Docker 免 K8s）</strong>：门口接待员 + 每台机器派驻<strong>贴身护工（NodeManager）+ 总控管家（Controller）</strong>，管编排、抓假死、崩了自动拉活；<br/>"
        f"3. {T_K8S} <strong>全量 Motor（K8s 全托管）</strong>：再配上 <strong>K8s + MindCluster 自动工程队</strong>，才有弹性扩缩容、坏卡 DP 减卡、自动换机重调度。"
    )}

    <h2 id="master-matrix">1. 一张表分清：哪些独立版就有？哪些必须全量？（源码实锤）</h2>
    <p>这张表直接对照 <code>MindIE-Motor</code> 源码和官方特性表核对过。<strong>发消息前扫一眼，再也不会张冠李戴！</strong></p>

    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>客户关心的具体功能（大白话）</th>
            <th>🟢 Coordinator Only<br/><small>独立网关 · 纯CPU 1条命令</small></th>
            <th>🟠 全量 Docker 版<br/><small>免K8s · 含护工+管家</small></th>
            <th>🔵 全量 K8s 版<br/><small>K8s + MindCluster</small></th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>P/D 两段转发 + 多进程抗高并发</strong><br/><small>Rust 共享内存账本 + 自带看门 Daemon 防崩</small></td>
            <td>✅ 默认就有</td>
            <td>✅ 有</td>
            <td>✅ 有</td>
          </tr>
          <tr>
            <td><strong>查慢请求：每条请求在 P/D 各花几秒</strong><br/><small>Prometheus 指标 + OpenTelemetry 全链路 Trace</small></td>
            <td>✅ 有（Trace 开关可配）</td>
            <td>✅ 有</td>
            <td>✅ 有</td>
          </tr>
          <tr>
            <td><strong>端口安全隔离 + 连续失败自动熔断摘流</strong><br/><small>管理口默认锁本机 127.0.0.1；坏机器连败 3 次自动熔断</small></td>
            <td>✅ 默认就有</td>
            <td>✅ 有</td>
            <td>✅ 有</td>
          </tr>
          <tr>
            <td><strong>Prefill KV 亲和路由 / 长短请求动态分桶</strong><br/><small>多轮省重复算力 / 大单小单分道（须 ≥2 个同类实例！）</small></td>
            <td>🟡 可开（需补 <code>coordinator.json</code>；暂不支持单端口多 DP 亲和）</td>
            <td>✅ 有（支持完整多 DP 亲和）</td>
            <td>✅ 有</td>
          </tr>
          <tr>
            <td><strong>流式回答一半断了：断点 Token 续推</strong><br/><small>仅限 vLLM、n=1、非工具调用；故障后须有其他健康机可切</small></td>
            <td>🟡 可开（JSON 开 <code>reschedule_config</code>）</td>
            <td>✅ 有</td>
            <td>✅ 有</td>
          </tr>
          <tr>
            <td><strong>空闲虚推探活（揪出端口通但显卡死锁的“假活”）</strong></td>
            <td>❌ <strong>没有！</strong>（独立版没护工，只能等请求连败被动熔断）</td>
            <td>✅ <strong>有！</strong>（NodeManager 护工负责）</td>
            <td>✅ 有</td>
          </tr>
          <tr>
            <td><strong>模型崩了容器内原地自动重拉 + 清 60GB 残留僵尸显存</strong></td>
            <td>❌ <strong>没有！</strong>（管不着后端容器生死）</td>
            <td>✅ <strong>有！</strong>（<code>EngineRelaunch</code> 默认生效）</td>
            <td>✅ 有</td>
          </tr>
          <tr>
            <td><strong>一份配置统一管多机 + 改两行数字切 4P4D/3P5D + KV 池化部署</strong></td>
            <td>❌ <strong>没有！</strong>（须客户自己起好各台 vLLM）</td>
            <td>✅ <strong>有！</strong>（<code>docker_deploy.py</code> + <code>vllm_to_motor.py</code>）</td>
            <td>✅ 有</td>
          </tr>
          <tr>
            <td><strong>控制面双机主备倒换（Coordinator / Controller 零单点）</strong></td>
            <td>❌ 默认单机无 ETCD</td>
            <td>🟡 可开（需额外配外部 ETCD 集群）</td>
            <td>✅ 原生自动编排</td>
          </tr>
          <tr>
            <td><strong>1P1D 单边挂掉 → 自动让好机器转单机混部顶住</strong></td>
            <td>❌ 默认关闭（独立版无引擎配置/无主动探测，不建议拿此推独立版）</td>
            <td>✅ 有（需显式开开关 + 满足 3 个门控）</td>
            <td>✅ 有</td>
          </tr>
          <tr>
            <td><strong>自动/手动弹性扩缩容（SLO 潮汐借卡）+ 缩容热 KV 迁移</strong></td>
            <td>❌ 没有</td>
            <td>❌ <strong>Docker 版也没有！</strong></td>
            <td>✅ <strong>仅 K8s 有</strong></td>
          </tr>
          <tr>
            <td><strong>物理坏卡 DP 域缩容 / 引擎快恢 / ScaleP2D / 坏机重建 Pod / 容器快照</strong></td>
            <td>❌ 没有</td>
            <td>❌ <strong>Docker 版也没有！</strong></td>
            <td>✅ <strong>仅 K8s 有</strong></td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 id="quick-jump">2. 你现在遇到什么情况？直接点对应那一页</h2>
    <div class="card-grid">
      <a class="doc-card" href="./tiers/">
        <div>
          <div class="dc-kicker">怕把功能说串了 · 先看这页</div>
          <div class="dc-title">02 · 三档功能严分 &amp; 6 个最容易混的坑</div>
          <p class="dc-desc">逐项讲透 <code>Coordinator Only</code>、<code>Docker 全量</code>、<code>K8s 全量</code> 到底谁有啥、谁没啥，专门点出 6 个千万别张冠李戴的雷区。</p>
        </div>
        <span class="dc-foot">彻底分清三档边界 →</span>
      </a>

      <a class="doc-card" href="./triage/">
        <div>
          <div class="dc-kicker">刚拿到一个局点 · 先判推不推</div>
          <div class="dc-title">03 · 什么痛点闭眼推？两台 A2 怎么判断？</div>
          <p class="dc-desc">讲清“单机裸 <code>tok/s</code> vs 达标有效吞吐”，5 类闭眼推信号、两台 A2 三种切法，以及 <code>1P1D</code> 摸底 3 问复制卡。</p>
        </div>
        <span class="dc-foot">看局点甄别标准 →</span>
      </a>

      <a class="doc-card" href="./proxy-replace/">
        <div>
          <div class="dc-kicker">客户在用社区 proxy · 只要最轻切入</div>
          <div class="dc-title">04 · 只推独立版：平替社区 Proxy 的 1 条命令</div>
          <p class="dc-desc">严守 <code>Coordinator Only</code> 真实边界！4 个纯大白话好处 + 替换前后 1 条命令对照 + 纯 CPU 官方容器零污染装法。</p>
        </div>
        <span class="dc-foot">拿 1 条平替命令 →</span>
      </a>

      <a class="doc-card" href="./cases/">
        <div>
          <div class="dc-kicker">两大真实客户局点 · 照着抄</div>
          <div class="dc-title">05 · 8 机 MiniMax 4P4D &amp; 双机裸 Docker DSV4</div>
          <p class="dc-desc">Tab 切换看两个完整案例：<code>MiniMax-M2.5-w8a8</code> 参数/EP/零基础介绍；双机 <code>1P1D</code> 坏卡两层兜底真相 + 两步推全量 Docker 版。</p>
        </div>
        <span class="dc-foot">进入实战案例全案 →</span>
      </a>

      <a class="doc-card" href="./chat-scripts/">
        <div>
          <div class="dc-kicker">现在就要发微信 · 一键连贯复制</div>
          <div class="dc-title">06 · 微信怎么聊（严格分档 5 轮短句剧本）</div>
          <p class="dc-desc">未部署找一线 5 轮 / 老局点回访 4 轮 / 直接面客 3 步。彻底修正前后分档冲突，每轮 2~3 句短话，一键复制发微信。</p>
        </div>
        <span class="dc-foot">直接复制微信话术 →</span>
      </a>

      <a class="doc-card" href="./faq/">
        <div>
          <div class="dc-kicker">客户正在追问 · 3 秒急救速查</div>
          <div class="dc-title">07–08 · 黑话秒译、防吹牛红线 &amp; 客户灵魂拷问</div>
          <p class="dc-desc">像直接聊天一样一问一答：先给 1 句大白话结论 + 档位徽章 + 可直接说的话，外加聊前 3 分钟打勾单。</p>
        </div>
        <span class="dc-foot">打开快查问答库 →</span>
      </a>
    </div>
    """
    pages.append(("", "首页：30 秒看懂全景", "home", [
        ("master-matrix", "1. 一张表分清三档功能"),
        ("quick-jump", "2. 按当前情况直接点进对应页"),
    ], p1_body))

    # =========================================================================
    # PAGE 02: 三档功能严分 (tiers/)
    # =========================================================================
    p2_body = f"""
    <div class="eyebrow">02 · 源码级严格拆解（全站最重要的一页）</div>
    <h1>独立版 vs Docker 全量 vs K8s 全量：绝对不能混！</h1>
    <p class="lead">
      之前之所以感觉容易看混，是因为很多人习惯把整个 Motor 的卖点打包一起说，说完又顺嘴推荐最轻的 <code>Coordinator Only</code>——结果客户真装了独立版才发现“虚推呢？自动重启呢？怎么都没有？”。下面按 <strong>MindIE-Motor 源码和 <code>supported_features.md</code></strong> 把三档彻底劈开！
    </p>

    <h2 id="tier-1">1. 🟢 档位一：Coordinator Only（独立网关模式）</h2>
    <div class="scope-banner is-solo-scope">
      {T_SOLO} <strong>本质：只是一个纯 CPU 独立“智能派单网关”</strong>（1 条命令 <code>python3 -m motor.coord</code> 启动，不装 Controller、不装 NodeManager、不碰客户后端容器）
    </div>

    <div class="tri-grid">
      <div class="tri-box" style="border-top-color:var(--green)">
        <strong class="tb-title">✅ 只敲 1 条默认命令就自带</strong>
        • P/D 两段转发（普通 <code>cpcd</code> / Layerwise <code>cdp</code>，支持 vLLM 和 SGLang）<br/>
        • 多进程高并发（Rust 共享内存无锁账本）+ <strong>自带看门 Daemon（Worker 崩了自动拉起）</strong><br/>
        • 管理端口锁本机 <code>127.0.0.1</code> 安全隔离 + 标准 <code>/liveness</code> <code>/readiness</code><br/>
        • <strong>被动请求熔断器</strong>（后端连续失败 3 次自动摘流，过会儿自动试探恢复）<br/>
        • Prometheus 指标 + 动态增删实例 API
      </div>
      <div class="tri-box" style="border-top-color:var(--amber)">
        <strong class="tb-title">🟡 补个 <code>coordinator.json</code> 也能开</strong>
        • <strong>OpenTelemetry 请求级 P/D Trace</strong>（查每条请求在 P/D 各花几秒）<br/>
        • <strong>Prefill KV 亲和路由</strong>（自动拉起本机 <code>kv-conductor + Render</code>；前提：<strong>≥2 台 P</strong> + P 开启 <code>--kv-events-config</code> + 挂模型目录分词；暂不支持单端口多 DP 亲和）<br/>
        • <strong>长短请求动态分桶（POC）</strong>（前提：<strong>≥2 个同类实例</strong> + 挂模型目录）<br/>
        • <strong>流式断点 Token 续推</strong>（前提：故障后仍有其他健康机可切 + vLLM + n=1 + 非工具调用）<br/>
        • 服务限流、API Key、推理 TLS
      </div>
      <div class="tri-box" style="border-top-color:var(--red)">
        <strong class="tb-title">❌ 独立版绝对没有！（千万别吹）</strong>
        • ❌ <strong>没有空闲虚推探活</strong>（抓不住“端口通但卡死锁”的假活）<br/>
        • ❌ <strong>没有模型崩了自动原地重拉</strong>（管不着后端容器）<br/>
        • ❌ <strong>没有自动清理 60GB 僵尸显存进程</strong><br/>
        • ❌ <strong>没有多机一键编排 &amp; 改配比 &amp; KV 池化拉起</strong><br/>
        • ❌ <strong>没有双机主备倒换</strong>（无 ETCD）<br/>
        • ❌ <strong>没有自动扩缩容 / DP 减卡 / 坏机重建</strong>
      </div>
    </div>

    <h2 id="tier-2">2. 🟠 档位二：全量 Motor（纯 Docker 模式 · 免 K8s）</h2>
    <div class="scope-banner is-docker-scope">
      {T_DOCKER} <strong>本质：门口正式接待员 + 每台机器驻守“贴身护工（NodeManager）” + 总控管家（Controller）</strong>（宿主机一条 <code>docker_deploy.py</code> 命令拉起，<strong>完全不需要 K8s！</strong>）
    </div>
    <ul>
      <li><strong>比独立版真正多出来的 4 项硬能力（全靠多了护工和管家）：</strong>
        <ol>
          <li><strong>空闲虚推探活（<code>sim_inference</code>）</strong>：低载时护工主动发微测试题 + 查显卡算力，抓出“端口还通但显卡早死锁”的静默假活，秒摘流；</li>
          <li><strong>模型崩了容器内原地自动重拉（<code>EngineRelaunch</code>，默认生效）+ 清残留显存</strong>：自动把杀不干净的 <code>VLLMWorker_DP</code> 孤儿显存进程清场，1~2 分钟原地复活；</li>
          <li><strong>一份 <code>user_config.json</code> 统一管多机 + <code>vllm_to_motor.py</code> 无缝转配置</strong>：不用手工维护多套 P/D/Proxy 脚本，改两行数字就能调 <code>4P4D / 3P5D</code>，并统一拉起 MemCache/Mooncake 二级 KV 池化、支持完整多 DP 亲和、EPD 分离与 D2D 权重加速；</li>
          <li><strong>高阶容错选项</strong>：满足门控时可开启 <code>1P1D</code> 单边故障转单机混部兜底；若现场配了外部 ETCD，还能开 Controller / Coordinator 双机主备（<code>docker/ha.md</code>）。</li>
        </ol>
      </li>
      <li><strong>⚠️ 诚实交底：纯 Docker 全量版依然没有哪些？（源码 <code>supported_features.md</code> 实锤！）</strong>
        <br/>没有自动/手动弹性扩缩容、没有容器快照、没有缩容前 KV 池化迁移、也没有 <code>DP 域缩容</code> / <code>引擎快恢（fast_recovery）</code> / <code>ScaleP2D</code> / <code>坏机实例重调度</code>——这些全都需要 K8s！
      </li>
    </ul>

    <h2 id="tier-3">3. 🔵 档位三：全量 Motor（K8s 全托管模式）</h2>
    <p>
      {T_K8S} 客户已有 K8s + MindCluster 底座时用 <code>deploy.py</code> 一键编排。在 Docker 全量基础上，<strong>K8s 独享 6 项生产最高阶大招</strong>：
    </p>
    <ul>
      <li><strong>自动/手动弹性扩缩容</strong>（SLO 零先验联合调整 P/D 配比，优雅摘流不掐断在途长对话） + <strong>缩容前热 KV 池化迁移</strong>；</li>
      <li><strong>硬件 Watch + 分级大集群快恢</strong>：<strong>引擎快恢（<code>fast_recovery</code>）</strong>、<strong>DP 域在线缩容（<code>dp_scale_down</code>）</strong>、<strong>ScaleP2D 故障恢复</strong>、<strong>整机故障换好机器重建 Pod（实例重调度）</strong>、<strong>容器快照极速拉起</strong>；</li>
      <li><strong>内置 ETCD 租约热备</strong>：控制面和数据面开箱自动主备倒换。</li>
    </ul>

    <h2 id="six-confusions">4. 6 个最容易张冠李戴的“千万别混”对照卡</h2>
    <div class="log-pair">
      <div class="log-case is-bad">
        <div class="lc-body-quote"><span class="lc-pill">❌ 混淆 1</span>“你用 1 条命令挂个独立 Coordinator，就能自动抓显卡假死，崩了自动帮你重启 vLLM！”</div>
        <div class="lc-explain"><strong>大错特错！</strong>独立版只管门口转发，<strong>没有虚推探活，也管不了后端容器重启</strong>（只能等请求连败 3 次被动熔断摘流）。想要虚推抓假死 + 自动原地重启 + 清残留显存，必须上 {T_DOCKER} 或 {T_K8S}！</div>
      </div>
      <div class="log-case is-bad">
        <div class="lc-body-quote"><span class="lc-pill">❌ 混淆 2</span>“你们没装 K8s 也没关系，装我们的纯 Docker 全量版一样有自动弹性扩缩容和物理坏卡 DP 减卡！”</div>
        <div class="lc-explain"><strong>大错特错！</strong>查过官方 <code>supported_features.md</code>：自动/手动扩缩容、<code>DP 域缩容</code>、<code>引擎快恢</code>、<code>ScaleP2D</code>、容器快照、实例重调度在 Docker Only 下全部是 <code>—</code>（不支持），这些都是 {T_K8S} 专属！</div>
      </div>
      <div class="log-case is-bad">
        <div class="lc-body-quote"><span class="lc-pill">❌ 混淆 3</span>“只敲 1 条 <code>python3 -m motor.coord --prefill ... --decode ...</code> 就能自动开启 KV 亲和路由和长短分桶！”</div>
        <div class="lc-explain"><strong>不对！</strong>不带 <code>--config</code> 的极简 1 条命令默认是基础负载均衡（<code>load_balance</code>）。想在独立版里开 KV 亲和或动态分桶，必须：① 有 <strong>≥2 个同类实例</strong>（单台 P 没法分）；② 追加 <code>--config coordinator.json</code> 且挂模型目录（亲和还需 P 引擎开 <code>--kv-events-config</code>）。</div>
      </div>
      <div class="log-case is-bad">
        <div class="lc-body-quote"><span class="lc-pill">❌ 混淆 4</span>“1P1D 只换个独立 Coordinator，坏一台机器就能零改动自动让另一台转单机混部！”</div>
        <div class="lc-explain"><strong>风险极大！</strong>源码 <code>coordinator.py:1258</code> 里独立模式默认强制关掉混部降级，开启必须传完整引擎嵌套 JSON 且满足 3 个门控（无 PP、D 不能开 <code>recompute_scheduler_enable</code>），且独立版没有 Controller 主动报障。真要推单边坏卡兜底，建议直接推 {T_DOCKER} / {T_K8S} 并先核配置！</div>
      </div>
      <div class="log-case is-bad">
        <div class="lc-body-quote"><span class="lc-pill">❌ 混淆 5</span>“纯 Docker 全量版天然自带双机主备倒换，不需要装任何其他组件。”</div>
        <div class="lc-explain"><strong>漏掉关键前提！</strong>Docker 版做 Controller / Coordinator 双机主备（<code>docker/ha.md</code>）需要现场准备一个 <strong>ETCD 集群</strong> 用于选主和持久化；没 ETCD 时是单点控制面（虽有 Daemon 守护进程自拉起，但不是跨机主备）。</div>
      </div>
      <div class="log-case is-good">
        <div class="lc-body-quote"><span class="lc-pill">✅ 一句话防混口诀</span><strong>独立版管“门口转发、多进程抗压、熔断、Trace、亲和/分桶”；Docker 全量加管“虚推、重启、清显存、多机编排、池化”；K8s 全量再加管“扩缩容、DP 减卡、换机重建”。</strong></div>
        <div class="lc-explain">记住这三句，不管客户问哪项功能，你 1 秒就能报出它该用哪一档！</div>
      </div>
    </div>
    """
    pages.append(("tiers/", "独立版 vs Docker 全量 vs K8s 全量", "tiers", [
        ("tier-1", "1. 🟢 独立版到底有啥/没啥"),
        ("tier-2", "2. 🟠 Docker 全量多了啥/缺啥"),
        ("tier-3", "3. 🔵 K8s 全量独享 6 大招"),
        ("six-confusions", "4. 6 个千万别混的红绿对照"),
    ], p2_body))

    # =========================================================================
    # PAGE 03: 什么客户该推？两台 A2 怎么判？ (triage/)
    # =========================================================================
    probe_1p1d = (
        "1P1D 这种双机串联架构挺典型的，我想顺便跟你确认三个小细节，好判断推哪一档合适：\n"
        "1. 他们现在门口是用社区自带的 load_balance_proxy 测试脚本串的，还是自己写的网关？\n"
        "2. 这套是实验室临时跑完分就拆，还是准备跑 24 小时压测正式接生产（或者后面还要加 P 机器扩 2P1D / 2P2D）？\n"
        "3. 1P1D 坏任意一台整套服务就全停了，他们目前对进程假死自动重启、清残留显存、还有 P/D 分段耗时排障有诉求吗？"
    )

    p3_body = f"""
    <div class="eyebrow">03 · 先判推不推，再判推哪档</div>
    <h1>什么客户闭眼推 Motor？两台 A2 到底有没有必要上？</h1>

    <div class="chat-qa" id="throughput-myth">
      <div class="cqa-q">
        <div class="cqa-q-text">🙋 你可能会问：“是不是客户想提升 Token 吞吐率，就建议他上 Motor？”</div>
        <span class="tier-pill is-none">⚠️ 常见误区</span>
      </div>
      <div class="cqa-a">
        <div class="cqa-tldr">
          <strong>💡 一句话大白话结论：千万别冲着“单机随机数据的极限裸 tok/s”去推 Motor！</strong>
          真正算矩阵乘法的是底层 <code>vLLM / SGLang</code>，不是 Motor。客户如果只拿 1 台机器、1 个实例、纯随机短句子跑极限打榜，装不装 Motor 数字几乎一模一样。<strong>Motor 真正拉高的是多机/多实例在首字（TTFT）和吐字（TPOT）达标前提下的“有效吞吐（Goodput）”和“生产稳定性”。</strong>
        </div>
        <p style="margin:0">说白了：单卡拼极限算力靠引擎；<strong>多卡多机拼“省重复计算、不堵车、崩了能自救、慢了查得出”靠 Motor。</strong></p>
      </div>
    </div>

    <h2 id="five-signals">1. 听到这 5 类客户痛点，闭眼推（顺手对应好该推哪一档！）</h2>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>优先级</th><th>客户痛点原话</th><th>对应推哪一档？</th><th>怎么帮他解？</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>No.1 最刚需</strong></td>
            <td>想上 <strong>多机 PD 分离</strong>（如 4P4D）或 <strong>多机大 EP</strong>，手工写脚本配对太折腾</td>
            <td>{T_DOCKER}<br/>或 {T_K8S}</td>
            <td>一份 <code>user_config.json</code> 统一编排拉起，改两行数字就能调 <code>4P4D / 3P5D</code> 配比，重启自动归队。</td>
          </tr>
          <tr>
            <td><strong>No.2 运维最买账</strong></td>
            <td>多机隔三差五<strong>显卡静默假死</strong>，半夜人工强杀残留 60GB 显存进程重拉</td>
            <td>{T_DOCKER}<br/>或 {T_K8S}</td>
            <td>护工 <code>NodeManager</code> 空闲虚推抓假死 + 自动清僵尸显存原地重拉（1~2 分钟复活）；若在 K8s 下还能坏卡减卡/换机重建。</td>
          </tr>
          <tr>
            <td><strong>No.3 体感提速最明显</strong></td>
            <td><strong>多轮 Agent / 代码 / 长文</strong>越聊首字越慢，或大请求把短问题全堵死（须 ≥2 实例）</td>
            <td>{T_SOLO_CFG}<br/>或全量版</td>
            <td><code>KV 亲和路由</code> 省重复算力接更多并发（有效吞吐自然涨），<code>动态分桶</code> 让大单小单分道；全量版还能统一配二级内存池。</td>
          </tr>
          <tr>
            <td><strong>No.4 零改造换测试脚本</strong></td>
            <td>自己用社区 <code>load_balance_proxy</code> 跑通了 PD，马上要跑长稳压测/上线</td>
            <td>{T_SOLO}<br/>（先换门口，再升全量）</td>
            <td>1 条命令原位替换测试脚本：多进程抗压 + Daemon 防崩 + 每条请求 P/D 分段耗时 Trace + 管理口上锁。</td>
          </tr>
          <tr>
            <td><strong>No.5 共享池降本</strong></td>
            <td><strong>K8s 共享卡池早晚潮汐明显</strong>，想弹性扩缩又怕原生 HPA 乱删 Pod 掐断长对话</td>
            <td>{T_K8S}</td>
            <td>基于 SLO 联合调 P/D 配比 + 等在途归零优雅摘流 + 缩容前热 KV 迁移。</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 id="two-a2">2. 两台 A2（16 卡）到底有没有必要上 Motor？看他怎么切！</h2>
    <p>别一刀切说“两台没必要”——两台 A2 有 3 种完全不同的切法，命运截然不同：</p>

    <div class="tri-grid">
      <div class="tri-box" style="border-top-color:var(--red)">
        <strong class="tb-title">❌ 切法 A：两台合拼成 1 个实例（如合跑 1 个 671B）</strong>
        总共只有 <strong>1 个实例</strong>，亲和选卡、分桶分流、切流兜底全是 <strong>0 收益</strong>。<br/><br/>
        <strong>决策：</strong>如果只是内部跑、有现成脚本，<strong>果断放过别硬推</strong>。
      </div>
      <div class="tri-box" style="border-top-color:var(--green)">
        <strong class="tb-title">✅ 切法 B：拆成 2~4 个独立混部副本（每台跑 1~2 个）</strong>
        Nginx 轮询会丢一半多轮缓存，且 1 台挂掉线上 50% 随机报错。<br/><br/>
        <strong>决策：</strong><strong>强烈推荐！</strong>轻推 {T_SOLO_CFG}（亲和+分桶+熔断），重推 {T_DOCKER}（加虚推+自动重启）。
      </div>
      <div class="tri-box" style="border-top-color:var(--amber)">
        <strong class="tb-title">⭕ 切法 C：拆成 1P + 1D（双机串联，最常见分水岭）</strong>
        只有 1 台 P 拿不到“多 P 挑卡”收益，但软肋极痛：<strong>坏任意一台整套全瘫，且门口多半挂着社区测试 proxy 脚本！</strong><br/><br/>
        <strong>决策：</strong>先发下面 3 问摸底，命中生产/压测/扩容就切入！
      </div>
    </div>

    <h2 id="probe-1p1d">3. 遇到双机 1P + 1D 局点：先发这 3 问确认推不推（一键复制）</h2>
    {chat_terminal("发给一线摸底双机 1P1D（3 句话问清要害）", probe_1p1d)}

    {verdict_box(
        "收到回复后怎么 3 秒拍板？",
        "• 回复“只是临时跑个分，挂了无所谓，以后也不扩” 👉 果断不推；",
        f"• 只要命中“门口用社区 proxy 脚本 / 马上跑 24h 压测上线 / 怕进程假死残留显存 / 以后要加 P 扩 2P1D”任意一条 👉 急压测先推 {T_SOLO}（<a href='../proxy-replace/'>看第 04 页 1 条命令平替</a>），上生产推 {T_DOCKER}（<a href='../cases/#case-dsv4'>看第 05 页双机全案</a>）！"
    )}
    """
    pages.append(("triage/", "什么客户该推？两台 A2 怎么判？", "triage", [
        ("throughput-myth", "误区：裸 tok/s vs 有效吞吐"),
        ("five-signals", "1. 闭眼推的 5 类客户痛点"),
        ("two-a2", "2. 两台 A2 三种切法分水岭"),
        ("probe-1p1d", "3. 双机 1P1D 摸底三问话术"),
    ], p3_body))

    # =========================================================================
    # PAGE 04: 只推独立版 · 平替社区 Proxy + 1 条命令 (proxy-replace/)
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
        "社区自带的 load_balance_proxy 在测试阶段跑通功能确实顺手，但它本身是从测试目录 toy_proxy 演进来的示例脚本，接生产流量有几个硬伤：\n"
        "1. 抗压与防崩：默认单进程接单且没守护进程，开了多进程也是 Python BaseManager 跨进程抢锁；Coordinator 独立模式底层是 Rust 共享内存多进程并发，且自带看门守护进程（Worker 崩了自动秒拉），不会挂一个脚本整套断流。\n"
        "2. 排障能定位：高并发出现慢请求时，proxy 只能看到总耗时；Coordinator 原生带 Prometheus 指标和 OpenTelemetry 请求级 Trace，10 秒就能查出具体慢在 P 还是慢在 D。\n"
        "3. 安全与扩容：proxy 把删实例、清缓存接口无密码裸挂在业务端口上；Coordinator 把管理口锁在 127.0.0.1 做安全隔离，带失败自动熔断，而且以后加第 2 台 P 机器时，补一份配置就能直接开基于真实存活 KV 块的亲和路由和动态分桶，不用推翻重搭。\n\n"
        "换它完全不用改你们现有的 vLLM 启动脚本，就是把门口那 1 条启动 proxy 的命令换成 1 条 python3 -m motor.coord 命令，零改造把“测试脚本”升级成“原厂正式网关”。（如果后面还想把模型假死自动重启、清残留显存也托管起来，咱们再切纯 Docker 全量版就行。）"
    )

    p4_body = f"""
    <div class="eyebrow">04 · 最轻切入武器（本页严格仅讲独立版，绝不混全量！）</div>
    <h1>只换门口：平替社区 Proxy 的 4 个大白话好处 + 1 条命令</h1>

    <div class="scope-banner is-solo-scope">
      {T_SOLO} <strong>本页严格限定在 <code>Coordinator Only</code> 独立模式！</strong>只把客户门口的 <code>load_balance_proxy_server_example.py</code> 换掉，不碰后端 vLLM 容器——因此<strong>绝不乱吹“虚推探活 / 模型自动重启”这些全量版才有的功能</strong>。
    </div>

    {verdict_box(
        "一句话大白话先说清：换了它，到底图个啥？",
        "不吹它能让单台机器“算得更快”，图的是零改造把门口的“单人兼职测试临时工（proxy）”换成“抗压、崩了自拉、慢了能查、接口上锁、以后扩容不用重搭”的原厂正式接待员！",
        "客户辛辛苦苦调通的 P 和 D 启动脚本一行都不用改，外部客户端请求的 IP、端口（比如 8001）也一个字都不用改。"
    )}

    <h2 id="plain-four">1. 纯大白话版：独立模式实打实的 4 个好处（全部是独立版真自带的！）</h2>
    <div class="card-grid">
      <div class="doc-card">
        <div>
          <div class="dc-kicker">{T_SOLO} 好处 01 · 更抗压，自己崩了能复活</div>
          <div class="dc-title">多进程无锁高速接单 + 自带看门守护（Daemon）</div>
          <p class="dc-desc">社区测试脚本默认只有 <strong>1 个单进程</strong> 接单（就算加 <code>--workers</code> 也是 Python 跨进程抢锁），而且没人看着，脚本报错退出整套服务就断了。<br/>独立版底层是 <strong>Rust 共享内存</strong> 多进程并发，自带看门守护进程，Worker 子进程崩了 1 秒内自己拉起，跑 24 小时压测稳得多。</p>
        </div>
      </div>
      <div class="doc-card">
        <div>
          <div class="dc-kicker">{T_SOLO_CFG} 好处 02 · 慢了不用瞎猜</div>
          <div class="dc-title">像查快递物流一样看清“到底慢在 P 还是 D”</div>
          <p class="dc-desc">高并发压测突然冒出 30 秒慢请求时，测试脚本只能看到“总共等了 30 秒”，分不清卡在读题机（P）还是写答案机（D）。<br/>独立版原生带 Prometheus 指标 + <strong>OpenTelemetry 物流追踪（Trace）</strong>，输入请求号 10 秒看清在 P 花几秒、在 D 花几秒。</p>
        </div>
      </div>
      <div class="doc-card">
        <div>
          <div class="dc-kicker">{T_SOLO} 好处 03 · 危险接口上锁 + 坏节点自动熔断</div>
          <div class="dc-title">对外不敞开管理口，后端连续报错自动摘流</div>
          <p class="dc-desc">测试脚本把“踢掉服务器、清空缓存”的危险管理接口无密码直接挂在业务端口上，连标准 <code>/health</code> 都没有（返 404）。<br/>独立版默认把管理口锁在 <code>127.0.0.1</code>（还可加 API Key），提供标准 <code>/liveness</code> <code>/readiness</code>，并自带<strong>请求失败熔断器</strong>（某台机器连败 3 次自动摘流止血）。</p>
        </div>
      </div>
      <div class="doc-card">
        <div>
          <div class="dc-kicker">{T_SOLO_CFG} 好处 04 · 以后加机器直接能用高级调度</div>
          <div class="dc-title">今天 1P1D 平滑接手，明天扩 2P/4P 直接开亲和与分桶</div>
          <p class="dc-desc">现在 <code>1P1D</code> 只有 1 台 P 确实没法选卡，但一旦后面加第 2、第 3 台 P，只需要补一份 <code>coordinator.json</code> 就能直接开启<strong>真实存活 KV 块亲和路由</strong>（不是 proxy 那种盲目死 Hash）、<strong>长短请求分桶</strong>和<strong>多实例流式断点续推</strong>，不用把网关推翻重写。</p>
        </div>
      </div>
    </div>

    <h2 id="honest-compare">2. 源码级双向实话对比（先肯定 proxy 测试轻便，再比硬差距）</h2>
    <div class="note">
      <div class="note-title">防露怯提醒：别瞎说“社区 proxy 只能单进程随机轮询”！</div>
      新版 <code>load_balance_proxy_server_example.py</code> 只有一个单文件免装包（测试期确实方便），也带了 <code>--workers</code>、长度估分和首句静态 SHA256 粘性。<strong>先认可它测试期顺手，再指出下面 5 条生产短板（且绝不把全量功能混进来），客户立刻服你！</strong>
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>对比项</th><th>社区 <code>load_balance_proxy</code> 示例脚本</th><th>🟢 Motor <code>Coordinator Only</code> 独立模式</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>多进程并发底座</strong></td>
            <td>多 Worker 靠 Python <code>BaseManager</code> 走 Socket 抢单线程锁改 <code>heapq</code></td>
            <td>{T_SOLO} Rust 共享内存账本（<code>libmindie_workload_shm.so</code>），无中心锁瓶颈</td>
          </tr>
          <tr>
            <td><strong>网关自身守护 &amp; 熔断</strong></td>
            <td>无进程守护，脚本崩溃即停服；后端挂掉靠单次重试硬撞</td>
            <td>{T_SOLO} 自带 <code>Daemon</code> 子进程崩溃秒拉 + 实例级连续失败熔断器（<code>CircuitBreaker</code>）</td>
          </tr>
          <tr>
            <td><strong>多 P 缓存亲和 &amp; 分桶</strong></td>
            <td>只对首句 <code>messages[0]</code> 算死 SHA256，不知道缓存早被挤没了；无分桶</td>
            <td>{T_SOLO_CFG} 挂 <code>kv-conductor</code> 按 ZMQ 真实存活块选卡 + 支持长短动态分桶（须 ≥2 实例）</td>
          </tr>
          <tr>
            <td><strong>可观测与慢请求定界</strong></td>
            <td>仅文本日志和 <code>/healthcheck</code>（<code>/health</code> 404），无指标无 Trace</td>
            <td>{T_SOLO} Prometheus 指标 + {T_SOLO_CFG} OpenTelemetry 请求级 P/D 分段耗时 Trace</td>
          </tr>
          <tr>
            <td><strong>安全隔离 &amp; 协议</strong></td>
            <td><code>/instances/remove</code>、<code>/reset_prefix_cache</code> 无鉴权裸挂业务口</td>
            <td>{T_SOLO} 推理/管理（默认 <code>127.0.0.1</code>）/观测三口分离；一套支持 <code>cpcd</code>、Layerwise <code>cdp</code>、vLLM/SGLang</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 id="one-cmd">3. “那 1 条命令”原位替换前后对照 + 开源镜像防踩坑</h2>
    <div class="log-pair">
      <div class="log-case is-bad">
        {chat_terminal("替换前 · 客户原来跑社区测试脚本的命令", cmd_before, is_code=True)}
      </div>
      <div class="log-case is-good">
        {chat_terminal("替换后 · 停掉旧脚本，原位换成独立模式的那 1 条命令", cmd_after, is_code=True)}
        <div class="lc-explain">看到 <code>Coordinator ready with 2 registered instances</code> 就通了！以后加第 2 台 P 只需追加 <code>--prefill '192.0.2.13:8100'</code>；想开多 P 亲和或 Trace 时追加 <code>--config ./coordinator.json</code>。</div>
      </div>
    </div>

    <div class="note is-warn">
      <div class="note-title">⚠️ 落地必防 1 个坑：纯开源 vllm-ascend 镜像里没有预装 motor 包！</div>
      <code>mindie-motor-coord</code> 不在公网 PyPI 上，千万别让客户联网空敲 <code>pip install mindie-motor-coord</code>！两种最稳做法：<br/>
      1. <strong>最干净零污染（强烈推荐）</strong>：别进客户跑模型的容器里乱装包！直接在宿主机用 <strong>MindIE-Motor 官方镜像</strong> 起一个<strong>不挂显卡的纯 CPU 小容器</strong>（<code>--net=host</code>），在里面直接敲上面那 1 条命令就行；<br/>
      2. <strong>离线包安装</strong>：新建独立 Python <code>venv</code>，安装随版本提供的离线 <code>mindie_motor_coord-*.whl</code>。
    </div>

    <h2 id="reply-proxy">4. 客户问“自带 proxy 够用了为啥要换”的标准大白话回复（一键复制）</h2>
    {chat_terminal("零混淆版回复（绝不把全量功能混进独立版里吹）", reply_proxy)}
    """
    pages.append(("proxy-replace/", "只换门口：平替 Proxy 的 1 条命令", "proxy", [
        ("plain-four", "1. 独立版真自带的 4 个大白话好处"),
        ("honest-compare", "2. 源码级双向对比表"),
        ("one-cmd", "3. 替换前后 1 条命令与零污染装法"),
        ("reply-proxy", "4. 客户反问的标准回复话术"),
    ], p4_body))

    return pages
