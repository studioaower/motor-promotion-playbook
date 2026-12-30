#!/usr/bin/env python3
"""Pages 05-08: Real cases, strictly-tiered WeChat scripts, jargon+redlines, conversational FAQ+checklist."""
from site_theme import (
    T_DOCKER,
    T_K8S,
    T_NO,
    T_SOLO,
    T_SOLO_CFG,
    chat_terminal,
    verdict_box,
)


def get_pages_b():
    pages = []

    # =========================================================================
    # PAGE 05: 两大真实局点照抄全案 (cases/)
    # =========================================================================
    mm_wechat = (
        "简单介绍一下：MindIE-Motor 是昇腾原厂开源的推理服务化调度与高可用组件。它不替换你们现有的 vLLM 引擎，而是架在你们这 8 台服务器（4P + 4D）前面做统一管控和智能派单。\n\n"
        "针对你们目前 8 机跑 MiniMax-M2.5 的 4P4D 架构，它主要帮咱们解决三件实际的事：\n"
        "1. 把 4 台 P 和 4 台 D 管成一个整体：多轮 Agent / 长代码请求自动派给有历史缓存的 P 节点省重复计算，长短请求也能分道防堵车；\n"
        "2. 8 台机器高可用兜底（全量模式）：任何 1 台 P 或 D 出现进程崩溃或显卡静默假死，自动探测秒级摘流切给另外 3 台顶住，并在容器内自动原地重启，不用人盯着；\n"
        "3. 慢请求白盒排障：每条请求落到了哪台 P、哪台 D、各耗时多少毫秒一眼能查到，调 4P4D 配比和查毛刺都省事很多。\n\n"
        "如果你们想先零改造小步试调度效果，可以先用纯 CPU 独立模式挂在现有 vLLM 前面；如果连 8 台机器统一编排和假死自动重启也一起省心管起来，直接上免 K8s 纯 Docker 全量版或 K8s 版就行。要不要拿现场环境对一组真实请求看看？"
    )
    mm_oral = (
        "看咱们规划的是 8 台机器跑 MiniMax-M2.5-w8a8 的 4P + 4D PD 分离，这刚好是 MindIE-Motor 最对口的场景。\n\n"
        "可以把 vLLM 理解成每台机器上干活的引擎，Motor 是架在这 8 台机器上面的“集群管家”——不改引擎内核，帮咱们把分散的 8 台机器拧成一个生产级服务：\n"
        "第一是智能派单，跑多轮代码和工具调用时，4 台 P 如果随机轮询会浪费四分之三的历史缓存，Motor 能做 KV 亲和选卡和长短分流；\n"
        "第二是省心运维（上全量版），8 台机器难免遇到单台假死或崩掉，Motor 能自动探测假死切给剩下 3 台不断服，并自动清显存原地拉活，一键改两行数字就能调 3P5D / 5P3D 配比；\n"
        "第三是排障透明，每条请求在 P 和 D 各花多少毫秒全有链路记录。\n\n"
        "不装 K8s 也能用纯 Docker 全量模式，或者先只挂一个纯 CPU 独立调度网关试效果。"
    )
    fallback_quote = (
        "两台 A2 跑 1P1D 如果裸跑社区测试脚本，坏任意 1 张卡导致一边停摆，整套 16 卡服务就 100% 瘫痪了；上了全量 Motor 之后分两层兜底：\n"
        "1. 如果是进程卡死或软故障（卡没物理死透），全量 Motor 的护工进程虚推检出后会自动清干净残留显存并在容器内原地重启，一两分钟恢复回 1P1D；\n"
        "2. 如果某台机器真物理坏死 1 张卡起不来了（284B 大模型少 1 张卡本机确实装不下），在满足配置条件并显式开启 Motor 的 PD 自动降级混部开关后，调度器可以把流量全切给另一台完好的 8 卡机器自动转成单机混部顶住，吞吐虽降但业务绝不会 100% 断服。\n"
        "（注：只有 K8s 全量模式下跑多 DP 且显存充裕的中小模型，坏卡那台机器本身才能做 DP 域减卡继续跑；284B 占满 8 卡的大模型就靠完好那台转混部兜底等换卡。）"
    )
    pitch_coord_plain = (
        "看了你们那份双机 1P1D 部署文档，两台机器的模型参数已经调得很扎实了。\n\n"
        "不过看你们门口转发请求用的还是社区例子里自带的那个测试脚本（proxy），接下来要跑 64 并发 24 小时稳定性压测和正式上线，它有几个隐患：默认单进程高并发容易卡、没看门守护崩了就断流、慢请求查不出慢在 P 还是慢在 D、管理接口也没做安全隔离。\n\n"
        "如果你们这几天急着压测不想动后面的 P 和 D 容器，最轻的办法就是只用 1 条命令把门口测试 proxy 换成我们原厂正式的 Coordinator 独立模式（纯 CPU 零侵入）：自带多进程无锁并发 + 看门守护防崩 + 请求级 P/D 耗时追踪 + 管理口安全隔离；而且后面加第 2 台 P 机器扩容也不用重搭网关。要不要先发个包平替试一下？"
    )
    pitch_full_docker = (
        "看了你们那份双机 1P1D 文档，模型参数已经调得很成熟了，不过看到文档里提到两个上线后挺头疼的运维点：一是门口用的还是社区测试 proxy 脚本，没守护也没法查每条请求在 P 和 D 各花几秒；二是进程异常退出后经常残留孤儿进程占死 60GB 显存，半夜机器如果假死还得人工上去循环查 PID 强杀重拉。\n\n"
        "其实你们现场不用装 K8s，直接用我们官方的 MindIE-Motor 纯 Docker 全量模式就能整套托管起来：\n"
        "1. 你们刚调好的模型和并行参数完全保留（有现成工具直接转成一份统一配置，不用手工维护三套脚本怕配不一致）；\n"
        "2. 每台机器多一个贴身护工进程，平时自动虚推探测显卡有没有假死，模型崩了自动清干净 60GB 残留显存进程并在容器内原地重启拉活，跑 24 小时压测和上线不用人通宵盯着；\n"
        "3. 门口转发同步升级为正式多进程网关，慢在 P 还是慢在 D 10 秒查清，满足条件时还能配单边故障自动转混部保不断服。\n\n"
        "如果这几天急着先压测，可以先用 1 条命令换门口独立网关；准备定版上线时，直接切纯 Docker 全量模式一键托管，你看咱们按哪个节奏对一下？"
    )

    p5_body = f"""
    <div class="eyebrow">05 · 照着抄的实战全案（每个卖点都已标清档位！）</div>
    <h1>两大真实局点拆解：8 机 MiniMax &amp; 双机裸 Docker DSV4</h1>
    <p class="lead">
      点击下方按钮切换两个真实典型客户局点——一个是<strong>零基础的 8 机黄金大单</strong>，一个是<strong>已经写好裸 Docker 脚本的双机 1P1D 攻坚局点</strong>。全部用大白话讲透，且严格标明每项能力属于哪一档。
    </p>

    <div class="tabs">
      <button type="button" class="tab-btn active" data-tab-group="cases" onclick="switchTab('cases', 'case-minimax', this)">案例一：8 机 4*1P + 4*1D 跑 MiniMax-M2.5（零基础）</button>
      <button type="button" class="tab-btn" data-tab-group="cases" onclick="switchTab('cases', 'case-dsv4', this)">案例二：双机裸 Docker 1P1D 跑 DSV4-Flash（推全量）</button>
    </div>

    <!-- ==================== CASE 1: 8-NODE MINIMAX ==================== -->
    <div id="case-minimax" class="tab-panel active" data-panel-group="cases">
      {verdict_box(
          "一句话结论：8 机 4*1P + 4*1D 是教科书级黄金目标局点，强烈推荐直接推全量 Motor！",
          "MiniMax-M2.5-w8a8 是 ~229B 的 MoE 模型（256 专家选 8，每次激活约 10B），W8A8 权重约 230GB 单机刚好装下：8 台 A2 单实例 EP=8，8 台 A3 单实例 EP=16。",
          f"有 K8s 推 {T_K8S}；无 K8s 推 {T_DOCKER}；如果客户极其保守只想先试水，才用 {T_SOLO_CFG} 先接管 4P4D 路由。"
      )}

      <h3 id="mm-specs">1. 30 秒吃透模型底牌（开会随口说出来，瞬间显专业）</h3>
      <ul>
        <li><strong>为啥客户用 <code>w8a8</code>？</strong> 原版是 Block-wise FP8（~230GB），昇腾 A2/A3 不支持原生直跑（仅 A5/950 支持），转 BF16 会胀到 ~458GB 单机装不下；转 <code>w8a8</code> 后 ~230GB，单台 A2(512G) 或 A3(1T) 都能独立装下 1 个实例并留够 KV 显存。</li>
        <li><strong><code>4*1P + 4*1D</code> 是多少 EP？</strong> 8 台机器跑 4 个 P + 4 个 D = <strong>每台机器独立跑 1 个单机实例</strong>（单机内 EP + 多实例水平扩展）。开启 <code>--enable-expert-parallel</code> 后 <code>EP = DP × TP</code>：<strong>A2 8 卡机就是 <code>EP=8</code></strong>（每卡 32 专家）；<strong>A3 16 Die 机就是 <code>EP=16</code></strong>（常见 <code>DP4+TP4+EP16</code>）。</li>
        <li><strong>顺手送客户的 3 个避坑彩蛋：</strong>① 量化设 <code>--quantization ascend</code>；② 开 EP 记得设 <code>HCCL_OP_EXPANSION_MODE=AIV</code> + <code>VLLM_ASCEND_ENABLE_FLASHCOMM1=1</code> 防乱码；③ 解析器配对 <code>--tool-call-parser minimax_m2</code> 和 <code>--reasoning-parser minimax_m2_append_think</code>。</li>
      </ul>

      <h3 id="mm-pains">2. 这套 8 机 4P4D 最可能踩的 5 个痛点（严格标清哪档解决！）</h3>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>8 机 4P4D 必踩痛点</th><th>解决需要哪一档？</th><th>大白话怎么帮他解？</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. 跨 8 机手工配对易错，且 4P4D 配比未必最优</strong>（长思考偏 D 重，长代码偏 P 重）</td>
              <td>{T_DOCKER} 或 {T_K8S}</td>
              <td>一份 <code>user_config.json</code> 统管 8 台机器，改两行实例数即可切 <code>3P5D / 5P3D</code> 实测最优吞吐。</td>
            </tr>
            <tr>
              <td><strong>2. 多轮 Coding Agent 缓存散落 4 台 P，命中率掉到 1/4</strong></td>
              <td>{T_SOLO_CFG} 或全量版</td>
              <td>开启 <code>KV 亲和路由</code>，把同一多轮会话精准派给手里有热缓存且不忙的那台 P（全量版还能配二级共享池与完整多 DP 亲和）。</td>
            </tr>
            <tr>
              <td><strong>3. 4 条超长代码仓任务把 4 台 P 全堵死</strong></td>
              <td>{T_SOLO_CFG} 或全量版</td>
              <td>开启 <code>长短请求动态分桶</code>，把几万字重单和一句话短问题分道放行。</td>
            </tr>
            <tr>
              <td><strong>4. 8 台里任意 1 台显卡“静默假死”，线上 25% 随机报错</strong></td>
              <td>{T_DOCKER} 或 {T_K8S}<br/><small>（独立版只能连败被动熔断，不能虚推和自动重启！）</small></td>
              <td>全量版护工 <code>空闲虚推</code> 抓假死秒摘流（剩下 3 台无感顶住）+ 容器内自动原地重拉；还可配流式断点续推。</td>
            </tr>
            <tr>
              <td><strong>5. 跨 8 机偶发慢请求，登 8 台机翻日志查不出谁慢</strong></td>
              <td>{T_SOLO_CFG} 或全量版</td>
              <td>开启 <code>OpenTelemetry Trace</code>，输入请求号 10 秒看清落到哪台 P、哪台 D、各花几毫秒。</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h3 id="mm-scripts">3. 客户一点不了解 Motor：两版零基础大白话介绍（直接复制）</h3>
      {chat_terminal("微信 / 群消息版（发给零基础客户，分清独立试水和全量托管）", mm_wechat)}
      {chat_terminal("开会 1 分钟口头开场白版", mm_oral)}
    </div>

    <!-- ==================== CASE 2: 2-NODE DSV4 1P1D ==================== -->
    <div id="case-dsv4" class="tab-panel" data-panel-group="cases">
      {verdict_box(
          "一句话结论：双机裸 Docker 跑通了 1P1D，照样能推全量 Motor！走“急压测先 1 条命令换独立网关 → 上线切免 K8s 纯 Docker 全量版”两步走！",
          "千万别逼 2 台裸 Docker 物理机装 K8s，也别在只有 1 台 P 的机器上乱吹“算得更快 / 前缀降 TTFT 30%”！",
          f"专打他文档里自己写出来的痛点：① 门口社区测试 proxy 不抗压/无守护/查不出慢在 P 还是 D（{T_SOLO} 解）；② 进程退出残留 60GB 僵尸显存、假死需半夜人工强杀、手工维护三套脚本怕不对齐（{T_DOCKER} 解）！"
      )}

      <h3 id="dsv4-traps">1. 先避开 3 个必死推销雷区（别撞枪口！）</h3>
      <div class="tri-grid">
        <div class="tri-box" style="border-top-color:var(--red)">
          <strong class="tb-title">🚫 雷区 1：吹“能算更快 / 前缀降 TTFT 30%”</strong>
          他只有 <strong>1 台 P</strong> 没得选卡，且他自己实测早期 <code>v0.23</code> 纯 Mooncake 下 P 不保留跨请求前缀缓存（共享前缀 TTFT 反而更慢）。吹提速必翻车！
        </div>
        <div class="tri-box" style="border-top-color:var(--red)">
          <strong class="tb-title">🚫 雷区 2：逼 2 台裸 Docker 机器装 K8s</strong>
          人家两台机直接 <code>docker run --net=host</code> 跑得好好的，让装 K8s 直接被拒。必须强调 <strong>免 K8s 的独立版 / 纯 Docker 全量版</strong>！
        </div>
        <div class="tri-box" style="border-top-color:var(--red)">
          <strong class="tb-title">🚫 雷区 3：吹“独立版也能自动重启、清显存、坏卡自动减卡”</strong>
          独立版只管门口转发！自动重启和清残留显存必须上 {T_DOCKER}；物理坏卡 DP 减卡仅 {T_K8S} 且 284B 7 卡根本装不下！
        </div>
      </div>

      <h3 id="dsv4-fault">2. 灵魂拷问：“两台 A2 跑 1P1D 万一坏掉 1 张卡，Motor 有兜底吗？”（源码实话）</h3>
      <div class="bs-pair">
        <div class="bs-box is-fix">
          <span class="bs-head">🛡️ 第一层兜底（最核心保命）· 跨机转单机混部 {T_DOCKER} / {T_K8S}</span>
          裸跑社区 proxy 时，P 或 D 坏 1 台整套 16 卡就 <strong>100% 瘫痪报 503</strong>。<br/>
          用全量 Motor 显式开启 <code>enable_pd_separation_fallback_to_hybrid: true</code> 后，坏一边时秒级把流量全切给<strong>另一台完好的 8 卡机器自动跑单机混部</strong>顶住（业务不断服）！<br/>
          <strong>⚠️ 3 个源码硬门控（开口前必核）：</strong>① 模板默认 <code>false</code> 需手动开；② P/D 不能开 <code>pp_size &gt; 1</code>，且 <strong>D 不能开 <code>recompute_scheduler_enable: true</code></strong>（源码 <code>_apply_pd_fallback_guard</code> 会自动禁用！）；③ D 的 <code>max-num-batched-tokens</code> 要留够算 Prefill 的余量。
        </div>
        <div class="bs-box is-impact">
          <span class="bs-head">🔧 第二层兜底（坏卡那台机器本身）· 分清软故障 vs 真物理烧卡</span>
          • <strong>软故障 / 进程卡死（卡没物理死透）</strong>：{T_DOCKER} / {T_K8S} 护工自动清干净残留显存并在容器内 <code>EngineRelaunch</code> 原地重拉（1~2 分钟复活回 1P1D）；<br/>
          • <strong>真物理坏死 1 张卡（只剩 7 张卡）</strong>：<code>DP 域缩容</code> 仅 {T_K8S} 支持且是整组摘除 DP（<strong>不能把 TP8 变成 TP7</strong>）。像 284B 这种占满 8 卡的大模型剩 7 卡装不下，本机起不来——老老实实靠左边第一层“好机器转混部”兜底等换卡！
        </div>
      </div>
      {chat_terminal("解释“1P1D 坏 1 张卡怎么兜底”的稳妥原话（一键复制）", fallback_quote)}

      <h3 id="dsv4-full">3. 还能推全量 Motor 吗？大白话讲清“全量纯 Docker 版”比独立版多啥！</h3>
      <ul>
        <li><strong>只装 {T_SOLO}（独立模式）</strong>：只在门口换了个靠谱的正式接待员；后厨机器要是假死了、残留进程占死 60GB 显存了，接待员管不着，还得人爬起来敲命令强杀。</li>
        <li><strong>上 {T_DOCKER}（免 K8s 纯 Docker 全量模式，<code>docker_deploy.py</code>）</strong>：多出贴身护工 + 总控管家，直击他文档里的 3 个痛点：
          <ol>
            <li><strong>自动虚推抓假死 + 容器内原地重启</strong>：24 小时压测和上线不用人通宵盯盘；</li>
            <li><strong>重启前自动清干净 60GB 残留僵尸显存</strong>：再也不用人工循环 <code>npu-smi</code> 查 PID <code>kill -9</code>；</li>
            <li><strong>一份配置统管双机 + <code>vllm_to_motor.py</code> 无缝迁移</strong>：不用手改 P/D/Proxy 三套脚本怕配错，升级正式镜像时还可直接复用 Motor 仓内 A2 256K 官方典配。</li>
          </ol>
        </li>
      </ul>

      <h3 id="dsv4-scripts">4. 胜率最高的“两步走”大白话沟通话术（一键复制）</h3>
      {chat_terminal("话术 A · 急着压测不想动后端？先推 1 条命令平替门口独立网关（仅讲独立版真能力）", pitch_coord_plain)}
      {chat_terminal("话术 B · 定版上线连护工一起上：直接两步走推全量纯 Docker 版", pitch_full_docker)}
    </div>
    """
    pages.append(("cases/", "两大实战案例（8 机 & 双机 1P1D）", "cases", [
        ("case-minimax", "案例一：8 机 4P4D MiniMax"),
        ("case-dsv4", "案例二：双机裸 Docker DSV4"),
    ], p5_body))

    # =========================================================================
    # PAGE 06: 微信怎么聊（分轮次短句剧本 · 严格分档修正版） (chat-scripts/)
    # =========================================================================
    r1 = (
        "XX 你好，我是推理开发部 Motor 组对接咱们局点的研发 XX。\n"
        "想跟你简单认个门，咱们现场目前主力跑的是哪款模型、大概几台机器？\n"
        "现在是用原生 vLLM 混部，还是已经上 PD 分离了？"
    )
    r2_a = (
        "多实例长上下文场景挺典型的，普通轮询容易丢历史缓存、长短请求互相堵。\n"
        "Motor 可以开 KV 亲和路由和长短请求动态分桶，专门压这类首字等待（TTFT）。\n"
        "现场目前有几台 P 实例，有没有挂 MemCache 或 Mooncake 二级内存池？"
    )
    r2_b = (
        "多机大 EP 确实最头疼这个，几十张卡绑在一个通信域里，1 张卡假死整组陪葬，人工清显存重拉动辄停服二三十分钟。\n"
        "全量 Motor 针对这个做了空闲虚推抓假活和容器内自动原地重拉（免 K8s 纯 Docker 版也支持，K8s 版还能做更轻量的快恢和减卡）。\n"
        "咱们现场底座是 K8s 还是裸机 Docker？"
    )
    r2_c = (
        "跑得稳挺好的，顺便问一句：他们门口转发用的是社区自带的 proxy 测试脚本，还是自己写的网关？\n"
        "平时如果压测遇到偶发慢请求，或者半夜进程假死残留显存，排障和恢复顺手吗？"
    )
    r3_solo = (
        "完全理解，现网稳定肯定排第一，真不需要一上来动 K8s 或改存量容器。\n"
        "如果咱们眼下主要是想解决门口转发抗压、慢请求 P/D 耗时定位或者多机亲和路由，可以先只装一个纯 CPU 的 Coordinator 独立模式——1 条命令挂在现有 vLLM 前面，后端容器一行不改。\n"
        "（注：独立版只管门口调度、熔断和 Trace；等后面需要自动抓显卡假死和自动重启模型时，再切免 K8s 的纯 Docker 全量版就行。）"
    )
    r3_docker = (
        "没装 K8s 完全没问题！很多人误以为全量 Motor 必须配 K8s，其实我们原生就有免 K8s 的纯 Docker 全量模式（docker_deploy.py）。\n"
        "你们调好的模型参数能用工具一键转成统一配置，不用改底座就能把虚推抓假死、崩了自动清显存原地重启和 P/D 全链路追踪都用起来。\n"
        "如果这几天只想零风险先试门口网关，也可以先用 1 条命令挂纯 CPU 独立模式过渡。"
    )
    r4 = (
        "我先发你一份一页纸的【部署模式与痛点对照说明】。\n"
        "你跟客户日常沟通时，帮忙顺带探探他们技术负责人的口风？\n"
        "如果对换掉测试 proxy、压长文 TTFT 或假死自动恢复感兴趣，我随时配合开个 20 分钟短会。\n"
        "咱们约在周 X 我再找你对一下反馈，你看行吗？"
    )
    r5 = (
        "XX 你好，刚整理了一份同款模型在昇腾上的【参数避坑小结】，发你备查。\n"
        "顺便问下，上次聊的跟客户探探 Motor 试测的事，最近有合适窗口吗？\n"
        "需要研发出配置或上会答疑的话，随时喊我就行。"
    )
    e1 = (
        "XX 你好，我是推理开发部 Motor 组对接咱们局点的研发 XX。\n"
        "想对一下目前线上 Motor 跑得稳不稳，主力模型和部署形态（K8s 还是 Docker、PD 分离还是混部）是啥？\n"
        "近期线上有没有出过异常毛刺或报错？"
    )
    e2 = (
        "明白，顺便帮你核下特性水位：像 KV 亲和、动态分桶、虚推探活和 OTel 链路追踪开起来了吗？\n"
        "如果跑的还是早期默认配置，可以把脱敏后的 user_config 发我瞄一眼，研发侧免费帮做个参数避坑体检。"
    )
    e3 = (
        "另外请教下，当初咱们把 Motor 推上去，客户最买账的是哪块能力？\n"
        "目前运维用下来，在慢请求 P/D 耗时定界或二期扩容上还有啥新诉求吗？"
    )
    e4 = (
        "收到，后续现网只要遇到 Motor 调度、池化或容错重拉相关的疑难问题，直接拉我就行。\n"
        "我先把针对咱们当前版本的调优和升级建议发你，咱们约在周 X 再碰一下看下个维护窗口开哪些。"
    )
    c_pos = (
        "MindIE-Motor 是昇腾开源的推理服务化层，不换大家的原生 vLLM / SGLang 引擎。\n"
        "按需分三档：最轻只要 1 条纯 CPU 命令换掉门口测试网关做多进程转发、亲和分桶和耗时追踪；全量纯 Docker 版免 K8s 就能管多机编排、虚推抓假死和自动清显存重启；K8s 全量版再加上弹性扩缩容和硬件快恢。"
    )
    c_poc = (
        "咱们不用动现网生产容器，找台空闲 CPU 起独立 Coordinator 挂载两套测试实例，或者在测试环境用纯 Docker 全量模式拉一套，拿你们真实业务的脱敏请求回放跑半天。\n"
        "重点看真实 TTFT 变化、慢请求 P/D 耗时追踪体验，全量版还可以现场拔掉一个进程验自动拉活——一切以真机实测为准。"
    )

    p6_body = f"""
    <div class="eyebrow">06 · 像真人聊微信一样推进（已彻底修正分档前后打架问题！）</div>
    <h1>微信怎么聊：分轮次短句剧本（直接一键复制）</h1>
    <p class="lead">
      每条只有 2~3 句短话，等对方回复再发下一条。<strong>本版最大的修复：第 2 轮和第 3 轮严格对齐档位——如果前面聊的是“假死自动重启”，第 3 轮就递“免 K8s 纯 Docker 全量版”，绝不再错误承诺“独立版也能自动重启”！</strong>
    </p>

    <div class="tabs">
      <button type="button" class="tab-btn active" data-tab-group="chat" onclick="switchTab('chat', 'tab-new', this)">未部署局点 · 找一线 5 轮</button>
      <button type="button" class="tab-btn" data-tab-group="chat" onclick="switchTab('chat', 'tab-old', this)">已部署老局点 · 4 轮回访</button>
      <button type="button" class="tab-btn" data-tab-group="chat" onclick="switchTab('chat', 'tab-cust', this)">直接面对客户 · 3 步上会节奏</button>
    </div>

    <div id="tab-new" class="tab-panel active" data-panel-group="chat">
      <h2 id="r1">第 1 轮：轻量破冰（只认门 + 问模型/几台机，0 推销）</h2>
      {chat_terminal("第 1 轮 · 首次打招呼（对方 10 秒能回）", r1)}

      <h2 id="r2">第 2 轮：顺着对方回复 3 选 1 接话（看准档位再抛钩子！）</h2>
      <div class="tabs">
        <button type="button" class="tab-btn active" data-tab-group="r2" onclick="switchTab('r2', 'r2-a', this)">分支 A：多实例长文/Agent 慢（独立版可开）</button>
        <button type="button" class="tab-btn" data-tab-group="r2" onclick="switchTab('r2', 'r2-b', this)">分支 B：多机大 EP 假死/重拉久（需全量版）</button>
        <button type="button" class="tab-btn" data-tab-group="r2" onclick="switchTab('r2', 'r2-c', this)">分支 C：说原生挺稳暂没诉求</button>
      </div>
      <div id="r2-a" class="tab-panel active" data-panel-group="r2">
        <p>{T_SOLO_CFG} / {T_DOCKER} 适用（前提：至少 2 个同类实例）：</p>
        {chat_terminal("第 2 轮（分支 A）· 抛 KV 亲和路由 + 动态分桶", r2_a)}
      </div>
      <div id="r2-b" class="tab-panel" data-panel-group="r2">
        <p>{T_DOCKER} / {T_K8S} 适用（<strong>注意：自动虚推重启必须全量版！</strong>）：</p>
        {chat_terminal("第 2 轮（分支 B）· 抛空闲虚推 + 容器内自动重拉", r2_b)}
      </div>
      <div id="r2-c" class="tab-panel" data-panel-group="r2">
        <p>顺手探探门口是不是社区测试 <code>proxy</code> 以及运维排障痛点：</p>
        {chat_terminal("第 2 轮（分支 C）· 不硬推，顺手摸排 proxy 与排障痛点", r2_c)}
      </div>

      <h2 id="r3">第 3 轮：对方说“没 K8s / 怕动现网”怎么接？（严分两条路，绝不打架！）</h2>
      <div class="bs-pair">
        <div>
          <p><strong>路子 A：上面聊的是“换 proxy / 查慢请求 / 亲和分桶”</strong> 👉 递 {T_SOLO} 台阶：</p>
          {chat_terminal("第 3 轮（路子 A）· 推纯 CPU 独立模式（并主动说清边界）", r3_solo)}
        </div>
        <div>
          <p><strong>路子 B：上面聊的是“假死自动拉活 / 清僵尸显存 / 编排”</strong> 👉 递 {T_DOCKER} 台阶：</p>
          {chat_terminal("第 3 轮（路子 B）· 推免 K8s 纯 Docker 全量模式", r3_docker)}
        </div>
      </div>

      <h2 id="r4">第 4 轮 &amp; 第 5 轮：锁小动作 + 隔周送干货跟进</h2>
      {chat_terminal("第 4 轮 · 递一页纸探口风 + 约下次回访时间", r4)}
      {chat_terminal("第 5 轮 · 隔周送参数避坑小结自然跟进", r5)}
    </div>

    <div id="tab-old" class="tab-panel" data-panel-group="chat">
      <p>老局点别搞“查岗填表”，用<strong>“免费帮看 <code>user_config</code> 参数避坑体检”</strong>切入最有效：</p>
      {chat_terminal("第 1 轮 · 问线上稳态与部署形态", e1)}
      {chat_terminal("第 2 轮 · 主动送 user_config 参数体检", e2)}
      {chat_terminal("第 3 轮 · 顺手收集成功打单点与运维新诉求", e3)}
      {chat_terminal("第 4 轮 · 锁维护窗口与研发直通兜底", e4)}
    </div>

    <div id="tab-cust" class="tab-panel" data-panel-group="chat">
      <div class="tri-grid">
        <div class="tri-box"><strong class="tb-title">第 1 步（前 10 分钟）：先问 3 件事</strong>① 多轮长文还是单轮短问答？<br/>② 几台机器、更痛首字慢还是假死重拉久？<br/>③ 底座是 K8s 还是裸机 Docker？</div>
        <div class="tri-box"><strong class="tb-title">第 2 步（对症下药）：只讲命中的 1 档</strong>• 只想换 proxy/查耗时/亲和 👉 讲 {T_SOLO}<br/>• 要多机编排/虚推/清显存重启 👉 讲 {T_DOCKER}<br/>• 有 K8s 要潮汐扩缩/DP 减卡 👉 讲 {T_K8S}</div>
        <div class="tri-box"><strong class="tb-title">第 3 步（收尾拍板）：落到真机回放</strong>绝不拍胸脯报死百分比，直接提议半天不动现网的旁路实测。</div>
      </div>
      {chat_terminal("听完客户三问后，两句话清晰定调（分清三档）", c_pos)}
      {chat_terminal("交流收尾：推动半天零风险旁路实测", c_poc)}
    </div>
    """
    pages.append(("chat-scripts/", "微信怎么聊：分轮次短句剧本", "chat", [
        ("r1", "第 1 轮：轻量破冰认门"),
        ("r2", "第 2 轮：按档位 3 选 1 抛钩子"),
        ("r3", "第 3 轮：没 K8s 严分两条路接话"),
        ("r4", "第 4–5 轮：锁动作与轻跟进"),
    ], p6_body))

    # =========================================================================
    # PAGE 07: 黑话秒译、大 EP 与防吹牛红线 (jargon-and-redlines/)
    # =========================================================================
    terms = [
        ("01", T_SOLO, "TTFT 与 TPOT", "帮咱们压长文首字等待（TTFT），稳住高并发吐字流畅度（TPOT）。", "TTFT 是发出问题到蹦出第 1 个字等几秒；TPOT 是后面吐每个字卡不卡肉眼。"),
        ("02", T_SOLO_CFG, "KV 亲和路由（KV Conductor）", "多台 P 下开 KV 亲和路由，按真实存活前缀块 + 负载加权选卡。", "把多轮对话派给“手里刚好有上文草稿且不忙”的那台机器，省掉重复读全文的算力（须 ≥2 台 P）。"),
        ("03", T_SOLO_CFG, "长短请求动态分桶（POC）", "长短混跑开动态分桶，防几万字大单堵死一句话短问题。", "像高速收费站把大货车和小客车分道放行（须 ≥2 个同类实例，且挂模型目录做分词）。"),
        ("04", T_SOLO_CFG, "流式断点 Token 续推", "流式吐字中途节点断连，入口带着已吐 Token 换机续推。", "答了一半后台挂了，前端屏幕不断流，后台换台健康机接着往后吐完（需有其他健康机可切，且限 vLLM/n=1/非工具调用）。"),
        ("05", T_DOCKER, "二级 KV 池化（MemCache / Mooncake）", "显存装不下的热前缀卸到主机大内存池跨机复用。", "显卡显存太小太贵，借服务器便宜的大内存建个共享草稿池，下一轮追问直接捞回来接着算（需提前留 2MiB 大页和足够内存）。"),
        ("06", T_DOCKER, "空闲虚推探活（防假活）", "低载期自动发微测试题验显卡算力，揪出端口通但卡死锁的假活。", "普通网关看端口还通就继续往黑洞派单；护工发一道微题验真活，发现假死秒摘流。<strong>仅全量版有！</strong>"),
        ("07", T_DOCKER, "EngineRelaunch 原地重启", "模型崩溃后护工自动清干净残留显存，在容器内直接重启进程。", "不用人工登机器强杀 60GB 僵尸显存、也不用重拉大镜像，1~2 分钟自动复活。<strong>仅全量版有！</strong>"),
        ("08", T_DOCKER, "PD 分离（Prefill-Decode 拆分）", "把吃算力的读题阶段（P）和吃显存带宽的写答案阶段（D）拆给不同机器。", "混跑时新进一个长文档会把正在吐字的老用户卡顿一下；拆开后两边各干各的互不打架。"),
        ("09", T_K8S, "大 EP（大规模专家并行）", "671B / 235B 这类 MoE 模型跨多机切分专家（EP16~EP128）拉高吞吐。", "几十张卡拼成大团队每张只存少量专家省出海量显存；痛点是 1 张卡坏整组陪葬，正是全量 Motor 的主场。"),
        ("10", T_K8S, "弹性 DP 减卡 / 引擎快恢 / ScaleP2D", "K8s 结合硬件事件走由轻到重的分级自愈，尽量不停整组。", "坏卡时免整组重拉几十 GB 权重把停服从半小时压到分钟级。<strong>仅 K8s 全量版 + 配套版本支持！</strong>"),
        ("11", T_K8S, "SLO 零先验动态扩缩容", "K8s 共享卡池按潮汐流量联合调 P/D 配比，缩容优雅摘流不丢热缓存。", "算准该加读题卡还是写答案卡，缩容前等手头长对话全答完再下线。<strong>仅 K8s 共享卡池支持！</strong>"),
    ]
    terms_html = "".join(f"""
    <details class="bug-card" open>
      <summary>
        <div class="bc-sum-main">
          <div class="bc-top-meta"><span class="bc-id">黑话 {tid}</span>{badge}</div>
          <h3 class="bc-title">{name}</h3>
        </div>
        <span class="bc-chev">展开/收起</span>
      </summary>
      <div class="bc-body">
        <div class="bs-pair" style="margin-top:0">
          <div class="bs-box is-fix"><span class="bs-head">🎙️ 开口怎么抛（显原厂专业）</span>{pro}</div>
          <div class="bs-box is-purple"><span class="bs-head">💬 客户一问怎么用大白话秒译</span>{plain}</div>
        </div>
      </div>
    </details>""" for tid, badge, name, pro, plain in terms)

    pitfalls = [
        ("场景 1 · 被问“首字（TTFT）能快多少？”",
         "“装上 Motor，你们线上 TTFT 直接降 30%！”",
         "如果客户全是单轮短问答，或者总共只有 1 台 P，实测 0% 提速当场社死。",
         "如果线上多轮长对话或长短混跑占比高且有 ≥2 台实例，开 KV 亲和与分桶能省大量重复算力（内部长文多轮基准测过两三成压降）；但具体省多少强依赖前缀重复率，拿你们真实日志旁路回放实测最准。"),
        ("场景 2 · 客户只有 2 台机没 K8s，问“坏卡能自动重启或减卡吗？”",
         "“挂个纯 CPU 独立 Coordinator 就能自动抓假死、原地重启，还能 1 分钟在线减卡！”",
         "三档全混了！独立版既不能虚推也不能重启；纯 Docker 全量版也没 DP 减卡；284B 大模型少 1 卡更装不下。",
         "把三档分开说清：独立版只管门口抗压、熔断和查耗时；想要假死自动抓、清残留显存原地重启，用免 K8s 纯 Docker 全量版；至于物理坏卡在线 DP 减卡，需要 K8s 全量版且受模型显存和并行度约束。"),
        ("场景 3 · 客户 4 台机器 100% 满载专用，跟人家推自动扩缩容",
         "“开启我们的 SLO 自动弹性扩缩容，高峰期自动扩容抗压！”",
         "客户卡池里一张空闲卡都没有，压根无卡可扩。",
         "SLO 自动扩缩容适合 K8s 多业务共享空闲卡池的潮汐场景；像咱们这种专卡专用全天候跑满的集群，把重点放在固定卡数下调最优 P/D 配比、开亲和分桶和防假死快恢上更实在。"),
        ("场景 4 · 社区刚发新模型，被问“今天能不能把全特性叠满上线？”",
         "“完全解耦，社区今天发的新模型今天全开 PD+池化+高阶容错直接上生产！”",
         "新模型首次叠满池化与高并发，激活峰值和分词参数未经校准极易 OOM。",
         "基础路由和监控解耦后接入非常快；但要把 PD 分离、二级池化和高阶容错叠满上生产高并发，主流模型直接用我们压测过的官方典配，全新模型咱们先小规模校准一轮显存水位再全量。"),
    ]
    pitfalls_html = "".join(f"""
    <h3 style="margin-top:20px">{st}</h3>
    <div class="log-pair">
      <div class="log-case is-bad">
        <div class="lc-body-quote"><span class="lc-pill">❌ 挖坑吹牛</span>{bad}</div>
        <div class="lc-explain"><strong>为什么必翻车：</strong>{why}</div>
      </div>
      <div class="log-case is-good">
        {chat_terminal("✅ 专业又留退路的稳妥说法", good)}
      </div>
    </div>""" for st, bad, why, good in pitfalls)

    p7_body = f"""
    <div class="eyebrow">07 · 开口有专业感，绝不吹牛翻车</div>
    <h1>专业黑话大白话秒译、大 EP 与防吹牛红线</h1>
    <p class="lead">
      每个黑话右上角都已标清它属于<strong>独立版 / Docker 全量 / K8s 全量</strong>哪一档；切到后面两个 Tab 可速查“大 EP 为什么离不开全量 Motor”和“防吹牛红绿灯”。
    </p>

    <div class="tabs">
      <button type="button" class="tab-btn active" data-tab-group="jr" onclick="switchTab('jr', 'jr-terms', this)">11 个高频黑话秒译（已标档位）</button>
      <button type="button" class="tab-btn" data-tab-group="jr" onclick="switchTab('jr', 'jr-ep', this)">1 分钟看懂“大 EP”</button>
      <button type="button" class="tab-btn" data-tab-group="jr" onclick="switchTab('jr', 'jr-red', this)">PPT 跑分真相 &amp; 防吹牛红绿对照</button>
    </div>

    <div id="jr-terms" class="tab-panel active" data-panel-group="jr">
      <div style="display:flex;gap:8px;justify-content:flex-end;margin-bottom:10px">
        <button type="button" class="tab-btn" onclick="toggleAllDetails(false)">全部折叠</button>
        <button type="button" class="tab-btn" onclick="toggleAllDetails(true)">全部展开</button>
      </div>
      {terms_html}
    </div>

    <div id="jr-ep" class="tab-panel" data-panel-group="jr">
      {verdict_box(
          "1 分钟大白话讲透“大 EP”",
          "MoE 大模型（如 DeepSeek 671B 有 256 个专家，每次只用 8 个）把专家跨多台机器切分到 16~128 张卡上，就叫大 EP——每张卡只存几个专家，省出大把显存装并发，但坏 1 张卡整组 64 卡全陪葬！",
          f"大 EP 强依赖跨机编排、假死秒抓、原地重拉和 K8s 分级快恢，所以遇到多机大 EP 局点必须推 {T_DOCKER} 或 {T_K8S}，千万别只推独立版。"
      )}
      <ul>
        <li><strong>为啥高并发不用两机传统 TP？</strong> 跨机大 TP 每层都要传完整激活张量通信墙极重，且每卡显存几乎被权重占死，并发一拉高吐字暴慢；大 EP 把专家摊薄到几十张卡上，并发和吞吐直接翻倍。</li>
        <li><strong>大 EP 三大死穴（全量 Motor 对症下药）：</strong>① 1 张卡假死整组陪葬停服半小时 → <code>空闲虚推 + 原地重拉 / K8s 分级快恢</code>；② 1 个 DP 进来超长请求，其余几十张卡每层同步干等 → <code>入口分桶 + 负载均衡</code>；③ 多机手工对齐 Rank 编号重启极易出错 → <code>统一配置自动注册归队</code>。</li>
      </ul>
    </div>

    <div id="jr-red" class="tab-panel" data-panel-group="jr">
      <div class="note is-warn">
        <div class="note-title">防翻车铁律：记住 4 个“零收益禁区”，开口绝不报死数字！</div>
        ① <strong>单轮无公共前缀短问答</strong>：KV 亲和 ≈ 0 收益；② <strong>总共只有 1 个同类实例（如 1P1D 的单台 P）</strong>：亲和选卡与动态分桶无法分流；③ <strong>没配 2MiB 大页或漏通 ZMQ 端口</strong>：池化与亲和直接失效或抖动；④ <strong>无空闲卡的满载专卡集群</strong>：动态扩缩容无卡可扩。
      </div>
      {pitfalls_html}
    </div>
    """
    pages.append(("jargon-and-redlines/", "黑话秒译、大 EP 与防吹牛红线", "jargon", [
        ("jr-terms", "11 个高频黑话秒译"),
        ("jr-ep", "1 分钟看懂大 EP"),
        ("jr-red", "防吹牛红绿对照"),
    ], p7_body))

    # =========================================================================
    # PAGE 08: 客户灵魂拷问速查（像聊天一样一问一答）+ 聊前自检 (faq/)
    # =========================================================================
    faqs = [
        ("q1", "arch", T_SOLO, "“我已经用原生 vLLM + Nginx 跑起来了，为啥还要多加一层 Motor？”",
         "Nginx 是瞎子，只管按连接数均分，既不懂 PD 分离，也不知道哪台卡有上文缓存、哪张卡算力早死锁了。",
         "如果客户只有单机 1 个实例跑低并发 Demo，坦诚承认 Nginx 够用；一旦上多机 PD 分离或多实例高并发，Nginx 就会踩三大坑：多轮对话轮询丢缓存、长文档和短问题混排互相堵死、端口通但显卡假死时继续往黑洞派单。最轻只需挂纯 CPU 独立版，想管假死重启再上全量版。",
         "记住：单机单实例别硬推！"),
        ("q2", "arch", T_DOCKER, "“我们生产没有 K8s（或者云平台不让装 CRD），还能用 Motor 吗？”",
         "完全能用！无 K8s 有两档可选：只要门口调度用 1 条命令独立版；要连编排、虚推、自动重启一起托管，用免 K8s 纯 Docker 全量版！",
         "重点向客户讲清两档区别：独立版纯 CPU 零侵入不改现有容器，只管转发/熔断/Trace/亲和；纯 Docker 全量版（docker_deploy.py）也不需要 K8s，多了护工进程负责虚推抓假死、崩了清残留显存原地重拉和多机统一配置。",
         "千万别把 K8s 独有的自动扩缩容、DP 域减卡吹成纯 Docker 版的功能！"),
        ("q3", "perf", T_SOLO_CFG, "“单轮短问答也能提速吗？KV 亲和和分桶到底啥业务才真快？”",
         "实话实说：全是等长、没公共前缀的纯单轮短问答，调度提速空间很小；多轮长文/Agent 靠亲和省算力，长短混跑靠分桶防堵车。",
         "① 多轮对话、Agent 工具调用、固定长系统提示词 RAG：靠 KV 亲和（须 ≥2 实例）复用上文草稿压降 TTFT；② 长短混跑：靠动态分桶隔离大货车和小客车；③ 如果全是等长短单轮，坦诚讲收益不在提速，而在全量版的假死自愈和 Trace 排障。",
         "一律落到“拿你们现场真实脱敏请求回放半天实测”，绝不拍胸脯报死百分比。"),
        ("q4", "perf", T_DOCKER, "“上 MemCache / Mooncake 二级 KV 池化对机器有啥硬要求？”",
         "三大硬红线：主机内存和 2MiB 大页留足、跨机网络协议按拓扑配对、ZMQ 事件端口打通。",
         "① 千亿大模型建议单机预留 64~192GB 内存给二级池，并按 NUMA 提前开好 2MiB HugePages 防 4KB 缺页抖动；② 机内/超节点内走 SDMA/URMA，跨独立物理机走 RoCE/host_tcp；③ 确认引擎 ZMQ 块事件端口与 KV Conductor 对齐，否则亲和命中率为 0。",
         "注意：二级池化统一拉起属于全量 Motor 能力，独立版不负责部署 Store 进程。"),
        ("q5", "ha", T_DOCKER, "“多加一层 Coordinator 会不会慢？它自己挂了会不会全网断流？”",
         "转发只多不到 1 毫秒；自带看门守护崩了秒拉，全量版配 ETCD 还能双机主备无单点。",
         "Coordinator 底层用 Rust 共享内存账本，转发延迟亚毫秒级，相比省下的几百毫秒重复计算可忽略；自身 Daemon 会秒级拉起崩溃 Worker。生产要跨机防单点时，K8s 版原生支持 ETCD 主备倒换，纯 Docker 全量版配外部 ETCD 也可开启 Controller/Coordinator 双机主备（且 Controller 重启期间在途推理不断流）。",
         "注意提醒：独立模式默认单机无 ETCD，不是跨机双活主备！"),
        ("q6", "ha", T_K8S, "“坏掉一张卡到底怎么兜底？K8s 的 HPA 也能扩缩，Motor 有啥区别？”",
         "分清楚档位：软故障靠全量 Docker/K8s 原地重启；真物理坏卡 1P1D 可开降级转混部；DP 减卡与 SLO 联合扩缩容仅 K8s 全量版有。",
         "① 坏卡兜底：软故障/假死走虚推摘流 + 容器内 EngineRelaunch（1~2 分钟复活）；1P1D 单边物理挂死可提前按门控开启转单机混部保不断服；多 DP 中小模型物理坏卡在 K8s 全量版可做 DP 域减卡。② 对比 K8s HPA：原生 HPA 分不清该扩 P 还是扩 D，删 Pod 会掐断长对话；Motor（K8s 版）联合算 P/D 最优比例且等在途归零再优雅下线。",
         "开口前必核客户是不是 K8s 环境、以及 D 有没有开冲突的 recompute 开关！"),
        ("q7", "ops", T_SOLO, "“Motor 魔改了 vLLM 吗？跟我们自己的顶层 AI Gateway 冲突吗？”",
         "不魔改引擎（原生社区 vLLM/SGLang 直接接）；跟顶层 AI Gateway 是上下游搭档，完全不冲突！",
         "① 引擎解耦：不改开源引擎内核，新模型社区能跑就能接进来；② 跟企业顶层网关分工：顶层 AI Gateway 像商场大门保安兼收银台（管鉴权、计费、选 DeepSeek 还是 Qwen）；Motor 是单家店里的后厨领班（管这一个模型几十张卡怎么 P→D 派单和保活），顶层网关把 Motor 当普通 OpenAI 后端转过来就行。",
         "遇到客户自研网关团队时，主动说“我们不碰鉴权计费，只做您网关后面的单模型内聚调度”，立刻化敌为友。"),
    ]

    faq_html = "".join(f"""
    <div class="chat-qa" id="{qid}" data-cat="{cat}">
      <div class="cqa-q">
        <div class="cqa-q-text">🙋 客户问：{q}</div>
        {badge}
      </div>
      <div class="cqa-a">
        <div class="cqa-tldr"><strong>💡 一句话大白话结论：</strong>{tldr}</div>
        <p>{detail}</p>
        <div class="cqa-warn"><strong>🛡️ 防挖坑边界：</strong>{warn}</div>
      </div>
    </div>""" for qid, cat, badge, q, tldr, detail, warn in faqs)

    p8_body = f"""
    <div class="eyebrow">08 · 像直接问人一样 3 秒拿答案</div>
    <h1>客户灵魂拷问速查 &amp; 开聊前 3 分钟打勾单</h1>
    <p class="lead">
      开会或聊微信被客户突然追问时，按标签一秒过滤——先看绿框里的<strong>一句话大白话结论</strong>和右上角<strong>档位徽章</strong>，心里立刻有底。
    </p>

    <h2 id="faq-list">1. 客户高频 7 问（对话式直答）</h2>
    <div class="tabs">
      <button type="button" class="tab-btn filter-tab active" onclick="filterCards('all', this)">全部 (7)</button>
      <button type="button" class="tab-btn filter-tab" onclick="filterCards('arch', this)">门槛与无 K8s (2)</button>
      <button type="button" class="tab-btn filter-tab" onclick="filterCards('perf', this)">性能与池化 (2)</button>
      <button type="button" class="tab-btn filter-tab" onclick="filterCards('ha', this)">坏卡与高可用 (2)</button>
      <button type="button" class="tab-btn filter-tab" onclick="filterCards('ops', this)">引擎解耦与网关 (1)</button>
    </div>
    {faq_html}

    <h2 id="checklist">2. 开聊前 3 分钟必核 4 件事（点击打勾，浏览器自动保存）</h2>
    <div style="display:flex;justify-content:flex-end;margin-bottom:10px">
      <button type="button" class="tab-btn" onclick="resetChecks()">↺ 重置勾选</button>
    </div>
    <div id="checklistWrap">
      <div class="check-card" id="chk-1" onclick="toggleCheck('chk-1')">
        <div class="check-box">✓</div>
        <div><strong>1. 先定清楚要推哪一档（绝不混着吹！）</strong><br/><small>只要换门口/Trace/亲和 👉 {T_SOLO}；要编排/虚推/自动重启清显存 👉 {T_DOCKER}；要潮汐扩缩/DP减卡 👉 {T_K8S}。</small></div>
      </div>
      <div class="check-card" id="chk-2" onclick="toggleCheck('chk-2')">
        <div class="check-box">✓</div>
        <div><strong>2. 确认客户规模是不是“单机单实例”</strong><br/><small>只有 1 个实例（或 1P1D 的单台 P）时，千万别吹 KV 亲和或分桶提速！改打压测稳定、排障和自动恢复。</small></div>
      </div>
      <div class="check-card" id="chk-3" onclick="toggleCheck('chk-3')">
        <div class="check-box">✓</div>
        <div><strong>3. 守住两条防翻车红线</strong><br/><small>不报死提速百分比（一律说拿真实流量回放实测）；不把 K8s 独有的 DP 减卡和扩缩容吹给 Docker 或独立版。</small></div>
      </div>
      <div class="check-card" id="chk-4" onclick="toggleCheck('chk-4')">
        <div class="check-box">✓</div>
        <div><strong>4. 微信发短句，收尾锁一个最小下一步</strong><br/><small>每次只发 2~3 句，收尾约定“发一页纸 / 1 条命令先换门口 / 周几再碰反馈”。</small></div>
      </div>
    </div>

    <script>
    function syncChecks() {{
      ['chk-1','chk-2','chk-3','chk-4'].forEach(id => {{
        const el = document.getElementById(id);
        if (el) el.classList.toggle('done', localStorage.getItem('motor-chk-v2-' + id) === '1');
      }});
    }}
    function toggleCheck(id) {{
      localStorage.setItem('motor-chk-v2-' + id, localStorage.getItem('motor-chk-v2-' + id) === '1' ? '0' : '1');
      syncChecks();
    }}
    function resetChecks() {{
      ['chk-1','chk-2','chk-3','chk-4'].forEach(id => localStorage.removeItem('motor-chk-v2-' + id));
      syncChecks();
    }}
    syncChecks();
    </script>
    """
    pages.append(("faq/", "客户灵魂拷问速查 & 聊前自检", "faq", [
        ("faq-list", "1. 客户高频 7 问直答"),
        ("checklist", "2. 开聊前 3 分钟必核 4 件事"),
    ], p8_body))

    return pages
