#!/usr/bin/env python3
"""Chapters 07 - 14 rich editorial content matching ascend-kv-hub visual style."""
from site_theme import CHECK_SVG, chat_terminal


def get_pages_2():
    pages = []

    # =========================================================================
    # CH 07: 未部署局点 · 找一线 5 轮渐进聊天法 (chat-new-site/)
    # =========================================================================
    r1 = (
        "XX 你好，我是推理开发部 Motor 组对接咱们局点的研发 XX。\n"
        "想跟你简单认个门，咱们现场目前主力跑的是哪款模型？\n"
        "用的是原生 vLLM 混部，还是已经上 PD 分离了？"
    )
    r2_a = (
        "这种长上下文场景挺典型的，原生轮询容易重复算前缀、长短互堵。\n"
        "Motor 有现成的 KV 亲和路由和长短请求动态分桶，专门压这类 TTFT。\n"
        "现场目前有挂 MemCache 或 Mooncake 二级 KV 池化吗？"
    )
    r2_b = (
        "多机大 EP 确实最头疼这个，All-to-All 域里单卡异常容易连坐整组卡死。\n"
        "我们针对大 EP 做了空闲虚推探活、Engine 原地重拉和断点 Token 续推。\n"
        "能帮现场省掉不少人工盯盘和整组删掉重拉的活。"
    )
    r2_c = (
        "跑得稳挺好的，那客户目前是纯靠外部 Nginx 做请求转发吗？\n"
        "平时如果遇到偶发慢请求，或者后续扩多实例，定界排障顺手吗？"
    )
    r3 = (
        "完全理解，现网稳定肯定排第一，不一定非要上 K8s 全家桶。\n"
        "现在 Motor 做了架构解耦，支持 Coordinator Only 纯 CPU 独立模式。\n"
        "不改客户现有 vLLM 容器，前面挂个轻量进程就能跑亲和路由与探活摘流。"
    )
    r4 = (
        "我先发你一份一页纸的【轻量挂载架构与适用场景说明】。\n"
        "你跟客户日常沟通时，帮忙顺带探探他们技术负责人的口风？\n"
        "如果对压降长文 TTFT 或大集群容错感兴趣，我随时拉专家配合开个 20 分钟短会。\n"
        "咱们约在周 X 我再找你对一下客户反馈，你看行吗？"
    )
    r5 = (
        "XX 你好，刚整理了一份同款模型多实例下的【调度与池化参数避坑小结】，发你备查。\n"
        "顺便问下，上次聊的跟客户探探轻量接入或技术交流的事，最近有合适窗口吗？\n"
        "需要研发出材料或者上会答疑的话，随时喊我就行。"
    )

    ch07_body = f"""
    <div class="eyebrow">Chapter 08 · 分轮次微信短句剧本</div>
    <h1>未部署局点：找一线接口人的 5 轮递进聊天法</h1>
    <p class="lead">
      <strong>核心秘诀：绝不在第一条消息里塞满特性！</strong>把原本两百字的大段宣讲拆成 5 次自然对话，每次只有 2~3 句短话（50 字左右），先认门问现状，等对方回一句、你再按他露出的痛点接一句专业钩子。
    </p>

    <figure class="diagram">
      <svg viewBox="0 0 780 124" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <marker id="ar7" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 8 5 L 0 9 z" fill="#C96442"/>
          </marker>
        </defs>
        <rect x="10" y="20" width="134" height="84" rx="11" fill="#252320"/>
        <text x="77" y="47" text-anchor="middle" font-size="12" font-weight="700" fill="#FAF9F5">第 1 轮 · 认门</text>
        <text x="77" y="68" text-anchor="middle" font-size="10.8" fill="#D4CFC5">只问模型与部署方式</text>
        <text x="77" y="87" text-anchor="middle" font-size="10.5" fill="#E89A7C">0 推销 · 10 秒能回</text>

        <rect x="166" y="20" width="138" height="84" rx="11" fill="#FBF0EB" stroke="#C96442" stroke-width="1.3"/>
        <text x="235" y="47" text-anchor="middle" font-size="12" font-weight="700" fill="#9E482B">第 2 轮 · 抛钩子</text>
        <text x="235" y="68" text-anchor="middle" font-size="10.8" fill="#3D3C38">按回复 3 选 1 接话</text>
        <text x="235" y="87" text-anchor="middle" font-size="10.5" fill="#C96442">抛 1~2 个专业黑话</text>

        <rect x="326" y="20" width="138" height="84" rx="11" fill="#EEF6F1" stroke="#2F6F55" stroke-width="1.3"/>
        <text x="395" y="47" text-anchor="middle" font-size="12" font-weight="700" fill="#246A49">第 3 轮 · 给台阶</text>
        <text x="395" y="68" text-anchor="middle" font-size="10.8" fill="#3D3C38">怕重不想动 K8s？</text>
        <text x="395" y="87" text-anchor="middle" font-size="10.5" fill="#246A49">亮纯 CPU 独立挂载</text>

        <rect x="486" y="20" width="134" height="84" rx="11" fill="#FFFFFF" stroke="#D5CFC2" stroke-width="1.3"/>
        <text x="553" y="47" text-anchor="middle" font-size="12" font-weight="700" fill="#191918">第 4 轮 · 锁动作</text>
        <text x="553" y="68" text-anchor="middle" font-size="10.8" fill="#3D3C38">递一页纸探口风</text>
        <text x="553" y="87" text-anchor="middle" font-size="10.5" fill="#6B6860">约定周 X 再对齐</text>

        <rect x="642" y="20" width="128" height="84" rx="11" fill="#FFFFFF" stroke="#D5CFC2" stroke-width="1.3"/>
        <text x="706" y="47" text-anchor="middle" font-size="12" font-weight="700" fill="#191918">第 5 轮 · 轻跟进</text>
        <text x="706" y="68" text-anchor="middle" font-size="10.8" fill="#3D3C38">送避坑小结做台阶</text>
        <text x="706" y="87" text-anchor="middle" font-size="10.5" fill="#6B6860">不干瘪硬催进度</text>

        <line x1="144" y1="62" x2="162" y2="62" stroke="#C96442" stroke-width="1.5" marker-end="url(#ar7)"/>
        <line x1="304" y1="62" x2="322" y2="62" stroke="#C96442" stroke-width="1.5" marker-end="url(#ar7)"/>
        <line x1="464" y1="62" x2="482" y2="62" stroke="#C96442" stroke-width="1.5" marker-end="url(#ar7)"/>
        <line x1="620" y1="62" x2="638" y2="62" stroke="#C96442" stroke-width="1.5" marker-end="url(#ar7)"/>
      </svg>
      <figcaption><strong>图 4 · 5 轮微信聊天推进节奏：</strong>每一轮只完成一个小目标，对方不回不刷第二条。</figcaption>
    </figure>

    <h2 id="round-1">第 1 轮：轻量破冰（只认个门 + 问现网跑啥，绝不推销）</h2>
    <p>发送目的：不提“梳理推广情况”，只问他最熟的模型和架构，对方随手 10 秒就能回复。</p>
    {chat_terminal("第 1 轮 · 首次打招呼（3 句话内）", r1)}

    <h2 id="round-2">第 2 轮：顺着对方回复接话（按痛点 3 选 1 抛专业钩子）</h2>
    <p>等一线回复后，点击下方对应标签切换话术（<strong>只挑最贴切的一条发，千万别全发</strong>）：</p>

    <div class="tabs">
      <button type="button" class="tab-btn active" data-tab-group="r2" onclick="switchTab('r2', 'r2-panel-a', this)">分支 A：跑多轮/长文/Agent 首字慢</button>
      <button type="button" class="tab-btn" data-tab-group="r2" onclick="switchTab('r2', 'r2-panel-b', this)">分支 B：跑多机大 EP 卡死/重拉慢</button>
      <button type="button" class="tab-btn" data-tab-group="r2" onclick="switchTab('r2', 'r2-panel-c', this)">分支 C：说原生 vLLM 挺稳暂没诉求</button>
    </div>

    <div id="r2-panel-a" class="tab-panel active" data-panel-group="r2">
      {chat_terminal("第 2 轮（分支 A）· 抛 KV 亲和路由 + 动态分桶 + 二级池化", r2_a)}
      <details class="sub-anatomy" open>
        <summary>对方若追问：“KV 亲和路由和长短动态分桶具体怎么做的？”</summary>
        <p><strong>接话解释：</strong>“<code>KV 亲和</code>是通过全局索引实时记住哪张卡显存或内存池里存有历史 KV 块，把多轮对话优先派给有热缓存的实例省掉重复 Prefill，同时加了负载权重防单卡过载；<code>动态分桶</code>是按注意力计算代价把几万字长文档和一句话短问题分流，不让大请求把短请求堵死。”</p>
      </details>
    </div>

    <div id="r2-panel-b" class="tab-panel" data-panel-group="r2">
      {chat_terminal("第 2 轮（分支 B）· 抛空闲虚推探活 + 原地重拉 + 断点续推", r2_b)}
      <details class="sub-anatomy" open>
        <summary>对方若追问：“虚推探活和断点 Token 续推是啥意思？”</summary>
        <p><strong>接话解释：</strong>“现网最怕端口还通但底层显卡已经通信死锁的‘假活’，<code>空闲虚推</code>就是在低负载时自动发一道极小测试题结合算力利用率验真活并秒级摘流；<code>断点续推</code>是流式输出一半实例挂了，入口带着已生成的半截 Token 自动切到好节点接着往后生成，前端不断流。”</p>
      </details>
    </div>

    <div id="r2-panel-c" class="tab-panel" data-panel-group="r2">
      {chat_terminal("第 2 轮（分支 C）· 不硬推，顺手探一下网关转发与慢请求定界痛点", r2_c)}
    </div>

    <h2 id="round-3">第 3 轮：打消“怕折腾现网”顾虑（亮出纯 CPU 独立挂载台阶）</h2>
    <p>只要一线流露出“客户没装 K8s / 自有云平台禁装 CRD / 不敢改存量容器”，立刻递出最轻台阶：</p>
    {chat_terminal("第 3 轮 · 亮出 Coordinator Only 纯 CPU 零侵入模式", r3)}
    <details class="sub-anatomy">
      <summary>对方若追问：“纯 CPU 独立模式和完整版差在哪？”</summary>
      <p><strong>诚实交底：</strong>“独立模式不需要 K8s、ETCD 和 Controller，零侵入接管存量 vLLM 的智能路由、分桶和故障摘流；但它不负责跨机重启对端容器或 K8s 自动扩缩。客户可以先用它零风险试出调度收益，后面按需再升级到托管模式。”</p>
    </details>

    <h2 id="round-4">第 4 轮：锁定极小下一步（递一页纸探口风 + 约定对齐时间）</h2>
    {chat_terminal("第 4 轮 · 锁定最小动作与下次回访时间", r4)}

    <h2 id="round-5">第 5 轮：隔周自然跟进（对方忙没回时，递干货当台阶）</h2>
    {chat_terminal("第 5 轮 · 带着同款模型避坑小结自然跟进", r5)}
    """
    pages.append(("chat-new-site/", "未部署局点：找一线 5 轮聊天", "chat", [
        ("round-1", "第 1 轮：轻量破冰认门"),
        ("round-2", "第 2 轮：按痛点 3 选 1 抛钩子"),
        ("round-3", "第 3 轮：亮纯 CPU 轻量台阶"),
        ("round-4", "第 4 轮：锁定最小下一步"),
        ("round-5", "第 5 轮：递干货自然跟进"),
    ], ch07_body))

    # =========================================================================
    # CH 08: 已部署老局点 · 4 轮回访与体检增效 (chat-existing-site/)
    # =========================================================================
    e1 = (
        "XX 你好，我是推理开发部 Motor 组对接咱们局点的研发接口人 XX。\n"
        "想跟你对一下目前线上 Motor 跑得稳不稳，主力承载的是哪款模型？\n"
        "现场跑的是 PD 分离还是混部架构，近期有没有出过异常毛刺？"
    )
    e2 = (
        "明白，顺便帮你核下特性水位：像 KV 亲和 + 二级池化、动态分桶、虚推快恢开起来了吗？\n"
        "如果跑的还是早期默认配置，可以把 user_config 脱敏发我瞄一眼。\n"
        "研发侧帮你做个参数体检，避开几个已知的多实例调度小坑。"
    )
    e3 = (
        "另外请教下，当初咱们把 Motor 推上去，客户最买账的是哪块能力？\n"
        "目前客户运维日常用下来，在 P/D 慢请求 Trace 定界或二期扩容上还有啥新诉求吗？"
    )
    e4 = (
        "收到，后续现网只要遇到 Motor 调度、池化或容错重拉相关的疑难问题，直接拉我就行。\n"
        "我先把针对咱们当前版本的【调优与升级建议】整理发你。\n"
        "咱们约在周 X 再碰一下，看看哪些可以在下个维护窗口帮客户开起来。"
    )

    ch08_body = f"""
    <div class="eyebrow">Chapter 09 · 老局点护航与二期增效</div>
    <h1>已部署老局点：找一线接口人的 4 轮回访与体检法</h1>
    <p class="lead">
      已部署局点最怕“纯收集台账式回访”。换个姿势：以<strong>“研发主动帮做线上 <code>user_config</code> 参数避坑体检 + 核查高阶增效特性是否真生效”</strong>切入，一线会非常乐意把现场情况交底给你。
    </p>

    <h2 id="ex-1">第 1 轮：问运行稳态与当前拓扑（30 秒摸底）</h2>
    {chat_terminal("第 1 轮 · 问线上稳态与主力模型拓扑", e1)}

    <h2 id="ex-2">第 2 轮：核对高阶特性水位（主动送配置避坑体检）</h2>
    <p>很多老局点装了 Motor 却只开了默认轮询，核心特性全关着或者参数没对齐：</p>
    {chat_terminal("第 2 轮 · 主动赠送 user_config 参数体检", e2)}
    <details class="sub-anatomy" open>
      <summary>一线若追问：“早期默认配置一般容易踩哪几个小坑？”</summary>
      <p><strong>原厂内行回答：</strong>“主要有三个高频配置点：① 多实例下亲和与负载权重（如高速 MemCache 下建议调优 <code>overlap_credit / load_weight</code>，2 个 Prefill 实例慎用默认门控策略）；② <code>ZMQ</code> 事件端口没绑对导致亲和调度静默收不到缓存块；③ 部分版本 Deployer 与镜像内 <code>render_config.enable</code> 需显式对齐。把脱敏配置发我一眼就能帮你核完。”</p>
    </details>

    <h2 id="ex-3">第 3 轮：顺势摸清当初打单切入点与二期新诉求</h2>
    {chat_terminal("第 3 轮 · 收集成功打单经验与客户运维新诉求", e3)}

    <h2 id="ex-4">第 4 轮：建立研发直通护航通道并锁定维护窗口</h2>
    {chat_terminal("第 4 轮 · 锁定升级维护窗口与研发直联兜底", e4)}
    """
    pages.append(("chat-existing-site/", "已部署老局点：4 轮回访体检", "chat", [
        ("ex-1", "第 1 轮：问稳态与模型拓扑"),
        ("ex-2", "第 2 轮：送配置避坑体检"),
        ("ex-3", "第 3 轮：挖打单经验与新诉求"),
        ("ex-4", "第 4 轮：锁维护窗口与直通护航"),
    ], ch08_body))

    # =========================================================================
    # CH 09: 直接面对客户 · 3 次接触节奏 (customer-cadence/)
    # =========================================================================
    c_pos = (
        "MindIE-Motor 是昇腾开源的推理服务化层，向下零侵入对接社区原生 vLLM / SGLang。\n"
        "我们不改大家的引擎内核，重点解决多实例 KV 亲和与分桶调度、多机大 EP 故障快恢，以及请求级 P/D 耗时白盒定界。"
    )
    c_poc = (
        "咱们不用动现网正在跑的生产容器，找一台空闲 CPU 节点起独立 Coordinator 挂载两组测试实例即可。\n"
        "拿咱们真实业务的脱敏请求回放跑半天对比，重点看真实 TTFT 变化、异常自动摘流与 P/D Trace 定界体验。\n"
        "等真机实测数据跑出来，咱们按实际收益再决定下一步怎么推广。"
    )

    ch09_body = f"""
    <div class="eyebrow">Chapter 10 · 面客技术交流节奏</div>
    <h1>直接面对客户：从破冰到半天旁路 POC 的 3 次接触节奏</h1>
    <p class="lead">
      直接上客户交流会时，<strong>最忌讳不管客户痛不痛、上来照着 PPT 念 40 分钟全特性</strong>。按“前 10 分钟三问摸底 → 只讲命中的 1~2 个核心机制 → 推动半天零停机旁路实测”三步走，客户最容易拍板。
    </p>

    <h2 id="step-1">第 1 步（开场前 10 分钟）：先问清 3 件事，再用两句话定调</h2>
    <div class="tri-grid">
      <div class="tri-box">
        <strong class="tb-title">① 问业务流量画像</strong>
        “咱们线上主要是多轮长上下文（如 Agent、知识库 RAG、代码辅助），还是单轮短问答？长短请求混跑明显吗？”
      </div>
      <div class="tri-box">
        <strong class="tb-title">② 问规模与头号痛点</strong>
        “主力模型是多少卡规模？平时更头疼高峰期首字响应慢（<code>TTFT</code> 高），还是多机偶发假死/掉卡恢复太慢？”
      </div>
      <div class="tri-box">
        <strong class="tb-title">③ 问基础设施红线</strong>
        “生产底座是标准 K8s，还是自有容器平台 / 裸机 Docker？对现网改造的侵入度有什么限制？”
      </div>
    </div>
    {chat_terminal("听完客户回答后，用这两句话给 Motor 精准定调", c_pos)}

    <h2 id="step-2">第 2 步（核心对标）：只讲命中的 1~2 个机制，同时亮明边界</h2>
    <div class="card-grid">
      <div class="doc-card" style="cursor:default">
        <div>
          <div class="dc-kicker">当客户痛在“长文慢 / 排队堵”</div>
          <div class="dc-title">主讲：KV 亲和路由 + 二级池化 + 动态分桶</div>
          <p class="dc-desc"><strong>专业点题：</strong>通过 <code>KV Conductor</code> 维护显存与 <code>MemCache / Mooncake</code> 全局前缀索引做负载加权选卡，并用注意力二次代价分桶隔离长短请求。<br/><strong>边界兜底：</strong>明确收益幅度取决于现场前缀重复度，提议用现场日志回放实测。</p>
        </div>
      </div>
      <div class="doc-card" style="cursor:default">
        <div>
          <div class="dc-kicker">当客户痛在“多机大 EP 停服久”</div>
          <div class="dc-title">主讲：空闲虚推探活 + 分级快恢 + 断点续推</div>
          <p class="dc-desc"><strong>专业点题：</strong>低载虚推结合算力核验抓静默假活；异常优先走容器内 <code>Engine 原地重拉</code> 或配套版本弹性减卡，配流式 <code>Token 断点续推</code>。<br/><strong>边界兜底：</strong>主动提出帮核对现场镜像与底座版本号，确认当前能开到哪一档快恢。</p>
        </div>
      </div>
    </div>

    <h2 id="step-3">第 3 步（收尾拍板）：提议“不动现网”的半天旁路回放实测</h2>
    {chat_terminal("交流收尾话术 · 推动零风险旁路 POC", c_poc)}
    """
    pages.append(("customer-cadence/", "直接面对客户：3 次接触节奏", "chat", [
        ("step-1", "第 1 步：开场三问摸底与定调"),
        ("step-2", "第 2 步：对症主讲 1~2 个机制"),
        ("step-3", "第 3 步：推动半天零停机旁路实测"),
    ], ch09_body))

    # =========================================================================
    # Helper to build Q&A chapters (Ch 10 - Ch 13)
    # =========================================================================
    def qa_card(qid, badge, badge_cls, question, pro_ans, plain_ans, boundary_tip):
        return f"""
        <details class="bug-card" id="{qid.lower()}" open>
          <summary>
            <div class="bc-sum-main">
              <div class="bc-top-meta">
                <span class="bc-id">{qid}</span>
                <span class="sev-pill {badge_cls}">{badge}</span>
              </div>
              <h3 class="bc-title">{question}</h3>
            </div>
            <span class="bc-chev">收起/展开</span>
          </summary>
          <div class="bc-body">
            {chat_terminal("🎙️ 第一层：先抛专业回答（立住原厂专家气场）", pro_ans)}
            <div class="bs-pair">
              <div class="bs-box is-purple">
                <span class="bs-head">💬 第二层：客户继续追问时的直白补刀</span>
                {plain_ans}
              </div>
              <div class="bs-box is-impact">
                <span class="bs-head">🛡️ 第三层：预期管理与防挖坑提醒</span>
                {boundary_tip}
              </div>
            </div>
          </div>
        </details>
        """

    # CH 10: 门槛篇 (qa-architecture/)
    ch10_body = f"""
    <div class="eyebrow">Chapter 14 · 客户常见疑问（一）</div>
    <h1>门槛篇：原生 vLLM + Nginx 够用了为啥要它？无 K8s 怎么上？</h1>
    <p class="lead">客户第一反应往往是“不想多维护一个组件”或“我们底座不让装 K8s 插件”。下面三道必考题帮你用专业架构视角破冰。</p>
    {qa_card("Q-01", "最高频必考", "is-p0",
      "“我们已经用原生 vLLM / SGLang + Nginx 跑起来了，为什么还要多引入一层 Motor？”",
      "通用七层网关（如 Nginx）对大模型内部状态是完全盲视的：一是无法完成 PD 分离架构下的跨实例两阶段协同转发；二是看不见各节点 HBM 与二级池里的 KV Block 前缀分布，也无法按注意力二次代价做长短请求动态分桶；三是遇到端口存活但底层 NPU 算力死锁的‘静默假活’时，Nginx 无法识别摘流，更做不到流式输出的断点 Token 续推。",
      "① Nginx 按连接数均分，但 64K 长文档和 50 字短问答计算量差几百倍，均分照样忙闲严重失衡；② 多轮对话轮询到不同机器会导致上一轮刚算好的缓存全白费；③ 显卡死锁但端口没断时，Nginx 还会把流量往黑洞里送。",
      "如果客户目前仅单机 1 个实例跑低并发短请求 Demo，坦诚认可 Nginx 暂够跑通功能；但只要扩多实例高并发、上 PD 分离或保生产高可用，通用网关就会见顶。")}
    {qa_card("Q-02", "消除底座阻力", "is-ok",
      "“我们生产环境没有 K8s（或公司自研云平台不允许装 MindCluster CRD），还能用 Motor 吗？”",
      "完全可以。新版 Motor 已经将平台部署适配层与容器内核心业务主干彻底解耦，提供三档独立部署模式：无 K8s 或不允许改动存量底座时，可直接选用 Coordinator Only 纯 CPU 独立包（无 K8s、无 ETCD、无 Controller，直连存量引擎），或在物理机使用 Docker Only 裸容器模式拉起完整管控与池化。",
      "客户现有跑得好好的 vLLM 容器一行配置都不用改，随便找台普通 CPU 机器起一个轻量调度入口挂上去，半天就能先把智能派单和故障摘流跑起来。",
      "务必同步说清边界：纯 CPU 的 Coordinator Only 模式只管路由调度与故障摘流，不负责替客户跨机重启对端容器或做 K8s 自动扩缩容。")}
    {qa_card("Q-03", "并行策略选型", "is-purple",
      "“我们跑 DeepSeek / Qwen3 用两台机器开传统 TP（张量并行）也能跑通，为什么要折腾多机大 EP + Motor？”",
      "跨机大 TP 每层都要对完整激活张量执行高频跨机 AllReduce，通信开销重且单卡冗余权重占比高，留给 KV Cache 的显存极少，并发一拉高 TPOT 就会急剧劣化。切到 DP + 大 EP（配合 PD 分离）后，单卡专家权重线性摊薄，显存容量与单卡吞吐大幅跃升；而大 EP 的多机 Rank 编排、单卡故障连坐和跨 DP 木桶效应正好由 Motor 兜底解决。",
      "两机大 TP 只适合低并发跑通功能，多机大 EP 才是高并发压低单 Token 成本的生产形态；Motor 就是帮客户把大 EP 的运维门槛抹平。",
      "若客户业务本身并发很低（仅内部几个人用），两机 TP 确实够用，不必强推大 EP，重点可放在请求级可观测与假死自动重拉上。")}
    """
    pages.append(("qa-architecture/", "门槛篇：为啥要用 & 无 K8s", "qa", [
        ("q-01", "Q-01 对比原生 vLLM + Nginx"),
        ("q-02", "Q-02 无 K8s / 禁装 CRD 怎么上"),
        ("q-03", "Q-03 两机 TP vs 多机大 EP"),
    ], ch10_body))

    # CH 11: 性能篇 (qa-performance/)
    ch11_body = f"""
    <div class="eyebrow">Chapter 15 · 客户常见疑问（二）</div>
    <h1>性能篇：什么场景真能快？单轮短问答有用吗？怎么试？</h1>
    <p class="lead">涉及性能指标时，越客观拆分业务场景、越主动点明资源红线，客户技术负责人越信任你。</p>
    {qa_card("Q-04", "防挖坑必考", "is-p1",
      "“KV 亲和调度和长短分桶到底在什么业务下真有收益？如果我们全是单轮短问答还有用吗？”",
      "这两项策略针对两类正交的流量特征：① KV 亲和路由 + 二级池化针对高前缀重合场景（多轮 Agent 工具调用、多轮长对话、固定长系统提示词 RAG、代码补全），前缀越长省掉的重复 Prefill 越显著；② 长短请求动态分桶不依赖前缀命中，只要线上存在明显长短请求混跑，就能按注意力二次代价隔离队头阻塞；③ 若全是等长、无公共前缀的纯单轮短问答，调度提速空间确实很小，此时价值主要在 RAS 容错与白盒运维。",
      "多轮长文靠‘复用历史草稿’省时间；单轮混跑靠‘大货车和小轿车分道’防堵车；如果全是买一瓶水的等长短请求，派单上确实省不出花来，实话实说最稳。",
      "严禁对未摸清流量分布的客户承诺固定百分比；统一建议抽取一段现场真实脱敏日志旁路回放实测。")}
    {qa_card("Q-05", "真机调优功底", "is-ok",
      "“开启 MemCache / Mooncake 二级 KV 池化对服务器内存和网络有什么硬性要求？”",
      "状态面兼容 MemCache、Mooncake、UCM 等多池化后端。高并发生产落地有三条工程红线：① 主机 DRAM 容量留足（千亿大模型建议单机 64GB~192GB 级防频繁驱逐写放大），并按 NUMA 提前预留 2 MiB HugePages 防回退 4KB 缺页抖动；② 单机或同超节点（HCCS / UB 域内）优先走 SDMA / URMA 高速直通，跨独立非超节点物理机规范走 RoCE / host_tcp 并保持节点通信库版本一致；③ 确保引擎 ZMQ 事件与 KV Conductor 订阅端打通。",
      "核心就是三件事：服务器空闲内存和 2MB 大页提前留够、机内与跨机网络协议按物理拓扑配对、缓存事件上报端口打通。",
      "提前把 2MiB 大页和跨机协议一致性点出来，能直接帮现场避开 80% 的池化部署踩坑。")}
    {qa_card("Q-06", "推动落地抓手", "is-purple",
      "“我们现网业务不能停，怎么用最小代价验证 Motor 在我们机器上的真实效果？”",
      "推荐三步零停机渐进验证：① 第一步（半天）：不动现网生产容器，找一台空闲 CPU 起 Coordinator Only 挂载测试环境的两组原生 vLLM 副本，用真实业务回放日志对比开关亲和/分桶前后的 TTFT；② 第二步（1~2 天）：针对长上下文业务挂载共享 KV 池并接入 OTel Trace 面板看命中率与分段耗时；③ 第三步：确认实测正收益后，随常规版本升级窗口切入托管模式。",
      "先在旁边拿两台测试副本回放半天真流量看真数，零停机、零底座改造，测出甜头再正式上。",
      "POC 前务必确认测试副本数 ≥ 2（单副本测不出亲和与分桶分流差异）。")}
    """
    pages.append(("qa-performance/", "性能篇：生效场景 & 旁路试测", "qa", [
        ("q-04", "Q-04 多轮 vs 单轮真实收益边界"),
        ("q-05", "Q-05 二级池化三大硬件配置红线"),
        ("q-06", "Q-06 半天零停机旁路 POC 方案"),
    ], ch11_body))

    # CH 12: 稳定篇 (qa-reliability/)
    ch12_body = f"""
    <div class="eyebrow">Chapter 16 · 客户常见疑问（三）</div>
    <h1>稳定篇：多一层会不会变单点？大 EP 坏卡怎么自愈？</h1>
    <p class="lead">生产运维团队最关心“加了 Motor 会不会引入新故障点”以及“多机大集群故障怎么快恢”。</p>
    {qa_card("Q-07", "消除单点顾虑", "is-ok",
      "“请求多经过一层 Coordinator 转发延迟大吗？如果 Motor 自己挂了会不会导致全网断流？”",
      "低开销与无单点由两层机制保障：① Coordinator 采用多进程 Infer Worker + 共享内存（SHM）架构，KV Conductor 内存前缀树查询仅微秒至亚毫秒级，相比几十毫秒至数秒的推理耗时可忽略；② 数据面内置 Daemon 守护秒级重拉异常子进程并支持 Master/Standby 主备倒换；控制面 Controller 基于 ETCD 租约热备，且控制面与数据面解耦——Controller 重启升级期间，在途推理路由零中断。",
      "转发耗时不到 1 毫秒，省下的重复计算是几百毫秒；而且调度器和控制器都支持双机主备，就算管理后台重启，前台正在跑的请求也完全不断。",
      "生产环境若追求零单点，部署时记得确认客户开启了 Coordinator 与 Controller 的主备副本配置，而非单副本测试配置。")}
    {qa_card("Q-08", "大集群核心卖点", "is-p0",
      "“多机大 EP 遇到单卡故障或静默假死时，Motor 具体怎么分级恢复？正在生成的请求会报错吗？”",
      "分三层闭环收敛故障半径：① 四路融合探活（心跳反查 + 健康轮询 + K8s 硬件 Watch + 低载空闲虚推算力核验），精准抓出假死且防高负载误杀；② 由轻到重分级快恢：轻度异常原地重试 → 配套版本下硬件坏卡走卡级弹性 EP 缩容（如 EP16→EP15 在线保活）→ 进程退出走容器内 EngineRelaunch 原地重启（免重拉镜像）→ 节点级故障走 Pod 重建 / 缩 P 保 D / PD 自动降级混部兜底；③ Coordinator 缓存已生成序列透明做流式断点 Token 续推，前端不断流。",
      "先发微测试题抓出假死卡，再按由轻到重能只重启进程就不重拉大容器、配套版本下能踢掉坏卡减卡跑就不停整组，答了一半的话换台好机器接着往下续。",
      "必须当场补一句版本前提：虚推摘流与容器内原地重启通用可用；卡级在线弹性减卡、容器快照与自动转混部需先核对现场镜像与 MindCluster 配套版本。")}
    {qa_card("Q-09", "对比云原生组件", "is-purple",
      "“K8s 自带 HPA 也能按指标自动扩缩容，Motor 的动态扩缩有什么区别？缩容会掐断在途长请求吗？”",
      "原生 HPA 看常规均值指标分不清当前是 Prefill Bound（首字排队）还是 Decode Bound（吐字慢或 KV 满），易受单异常实例污染或引发 P/D 独立扩缩抢卡震荡。Motor 采用 3 秒零先验在线容量回归 + 120 秒抗毛刺窗口，在单池总卡数预算内联合求解最优 P/D 配比，同时也支持导出角色指标兼容 K8s HPA（单写者互斥）。缩容前经 Drain Gate 先 PAUSE 摘流，确认路由与引擎双侧在途请求归零后再删 Pod，并可配合池化解耦或缩容前热 KV 迁移保住热缓存。",
      "普通 HPA 分不清该加读题卡还是写答案卡，容易乱扩缩；Motor 能算准 P/D 最优比例，而且缩容前一定会等老机器上手头的长对话全答完再下线。",
      "仅在 K8s 共享卡池且有潮汐错峰需求时推荐动态扩缩；固定专卡满配集群重点推荐固定 P/D 配比调优。")}
    """
    pages.append(("qa-reliability/", "稳定篇：大 EP 快恢 & 无单点", "qa", [
        ("q-07", "Q-07 转发开销与双主备无单点"),
        ("q-08", "Q-08 大 EP 四路探活与分级快恢"),
        ("q-09", "Q-09 对比 K8s HPA 与零中断缩容"),
    ], ch12_body))

    # CH 13: 兼容与运维篇 (qa-ops/)
    ch13_body = f"""
    <div class="eyebrow">Chapter 17 · 客户常见疑问（四）</div>
    <h1>兼容与运维篇：魔改引擎了吗？跟顶层网关冲突吗？慢了怎么查？</h1>
    <p class="lead">打消客户架构团队对“开源社区升级绑定”“内部网关职责打架”以及“PD 分离排障黑盒”的最后三层顾虑。</p>
    {qa_card("Q-10", "社区生态兼容", "is-ok",
      "“Motor 是不是深度魔改了 vLLM / SGLang？以后社区升新版本、出新模型我们会被卡脖子吗？”",
      "不会。Motor 已完成与推理引擎的彻底解耦：移除了早期紧耦合的 EngineServer，核心业务不侵入修改引擎源码，请求前处理复用原生 vLLM Render 进程，启动参数对齐开源社区。社区原生镜像无需打补丁即可直接接入智能路由、分桶与可观测体系；仅卡级弹性 EP 等深度软硬协同能力作为可选扩展接口按需启用，无版本锁定风险。",
      "引擎还是社区原汁原味的 vLLM / SGLang，我们不绑架引擎内核，新模型社区能跑就能接进来。",
      "同时坦诚补充：主流模型可直接复用官方多机压测过的黄金典配；全新模型若首次把 PD 分离 + 池化 + 高阶容错一次性叠满，建议先做一轮小规模显存水位校准再全量。")}
    {qa_card("Q-11", "企业架构协同", "is-purple",
      "“我们公司顶层已经有统一的 AI Gateway（负责鉴权、计费、多模型路由），跟 Motor 冲突吗？”",
      "完全不冲突，属于标准的上下游分层黄金搭档：企业顶层 AI Gateway 管‘模型服务之间’（南北向鉴权、多租户配额计费、决定路由给 DeepSeek 服务还是 Qwen 服务）；下层 Motor Coordinator 管‘单个模型服务内部’（P→D 两阶段配对转发、Token 级 KV 前缀亲和选卡、注意力分桶与断点 Token 续推）。顶层网关只需把 Coordinator 当成一个标准 OpenAI 后端转发即可。",
      "顶层网关像商场大门保安兼收银台（管谁能进、去哪家店、收多少钱）；Motor 是店里的后厨领班（管店里几十张卡怎么配合把菜最快炒出来），两层各司其职。",
      "遇到客户内部有自研网关团队时，主动强调‘我们不碰鉴权计费，只做您网关后面的单模型内聚调度器’，立刻化敌为友。")}
    {qa_card("Q-12", "运维排障利器", "is-ok",
      "“上了 PD 分离和二级池化后链路变长了，线上出现慢请求怎么快速定界是谁慢？”",
      "Motor 内置标准化 Observability（OBS）可观测进程，原生输出 Prometheus 指标与 OpenTelemetry（OTLP）调用链：① 每条请求生成独立全链路 Trace，输入 Request ID / Trace ID 即可在瀑布图直看所落 Prefill Pod IP 耗时与 Decode Pod IP 的 TPOT，10 秒完成 P/D 定界；② 提供 DP / 实例 / 服务三层指标下钻排查单 DP 局部热点；③ 提供 KV 池化诊断台实时展示分层命中率、读写带宽与高水位驱逐预警。",
      "以前慢了只能靠猜和翻好几台机器日志；现在输入请求号，一眼就能看到读题花了几毫秒、写答案花了几毫秒、落到了哪台机器上。",
      "如果客户已有 Grafana / Tempo / Jaeger 监控底座，直接强调标准 OTLP / Prometheus 接口开箱对接，无需另建监控烟囱。")}
    """
    pages.append(("qa-ops/", "兼容运维篇：引擎解耦 & Trace", "qa", [
        ("q-10", "Q-10 社区引擎解耦不卡升级"),
        ("q-11", "Q-11 与企业顶层 AI Gateway 分工"),
        ("q-12", "Q-12 请求级 P/D Trace 白盒定界"),
    ], ch13_body))

    # =========================================================================
    # CH 14: 开聊前 3 分钟必核 4 件事 (precall-checklist/)
    # =========================================================================
    ch14_body = """
    <div class="eyebrow">Chapter 18 · 聊前 3 分钟交互核对单</div>
    <h1>每次开聊前 3 分钟必核的 4 件事（点击打勾自检）</h1>
    <p class="lead">
      无论是给一线发第一条微信，还是进客户技术交流会前，花 3 分钟逐条点选核对下面 4 件事（打勾状态保存在本地浏览器，可随时一键重置）。
    </p>

    <div style="display:flex;justify-content:flex-end;margin-bottom:12px">
      <button type="button" class="tab-btn" onclick="resetChecks()">↺ 重置本页勾选状态</button>
    </div>

    <div id="checklistWrap">
      <div class="check-card" id="chk-1" onclick="toggleCheck('chk-1')">
        <div class="check-box">✓</div>
        <div>
          <h3 style="margin:0 0 6px;font-size:16px">1. 今天第一轮只选定 1 个最痛钩子（绝不一上来全倒出来）</h3>
          <p style="margin:0;font-size:14px">
            • 对方跑多轮 Agent / 知识库长文 👉 只抛 <code>KV 亲和路由 + 长短动态分桶</code><br/>
            • 对方跑 DeepSeek 671B / Qwen3-235B 多机大 EP 👉 只抛 <code>空闲虚推防假活 + 原地重拉 / 断点续推</code><br/>
            • 对方没 K8s 或怕动存量 <code>vLLM</code> 👉 只抛 <code>Coordinator Only 纯 CPU 零侵入独立挂载</code><br/>
            • 对方是已部署老局点 👉 只抛 <code>赠送 user_config 参数避坑体检 + P/D Trace 定界</code>
          </p>
        </div>
      </div>

      <div class="check-card" id="chk-2" onclick="toggleCheck('chk-2')">
        <div class="check-box">✓</div>
        <div>
          <h3 style="margin:0 0 6px;font-size:16px">2. 抛出的专业黑话，脑子里已备好被追问时的“二段式解释”</h3>
          <p style="margin:0;font-size:14px">
            随时可打开 <a href="../jargon-dictionary/" onclick="event.stopPropagation()">Ch 04 · 专业黑话与追问词典</a>：对技术负责人给<strong>一句话工程定义</strong>，对项目经理/业务方补<strong>一句话直白比喻</strong>。
          </p>
        </div>
      </div>

      <div class="check-card" id="chk-3" onclick="toggleCheck('chk-3')">
        <div class="check-box">✓</div>
        <div>
          <h3 style="margin:0 0 6px;font-size:16px">3. 已守住两条防翻车红线（不许诺死百分比、不跨版本吹高阶快恢）</h3>
          <p style="margin:0;font-size:14px">
            • 被问能快多少 👉 答“内部长文多轮基准集测到过两三成优化，但强相关于现场前缀重复率，拿真实流量回放实测最准”；<br/>
            • 被问坏卡多久恢复 👉 未核对客户实际镜像与 MindCluster 版本前，只讲“虚推秒摘流 + 容器内进程原地重拉”，不盲吹“1 分钟在线减卡无感恢复”。
          </p>
        </div>
      </div>

      <div class="check-card" id="chk-4" onclick="toggleCheck('chk-4')">
        <div class="check-box">✓</div>
        <div>
          <h3 style="margin:0 0 6px;font-size:16px">4. 沟通收尾前锁定一个“零负担最小下一步”</h3>
          <p style="margin:0;font-size:14px">
            • 对一线：递一页纸轻量方案探口风 + 明确约好<strong>周几再碰一次反馈</strong>；<br/>
            • 对客户：提议<strong>不动现网生产容器，找 1 台空闲 CPU 起独立 Coordinator 挂载两组测试副本做半天真实日志回放 POC</strong>。
          </p>
        </div>
      </div>
    </div>

    <script>
    function syncChecks() {
      ['chk-1','chk-2','chk-3','chk-4'].forEach(id => {
        const el = document.getElementById(id);
        if (!el) return;
        const v = localStorage.getItem('motor-chk-' + id) === '1';
        el.classList.toggle('done', v);
      });
    }
    function toggleCheck(id) {
      const cur = localStorage.getItem('motor-chk-' + id) === '1';
      localStorage.setItem('motor-chk-' + id, cur ? '0' : '1');
      syncChecks();
    }
    function resetChecks() {
      ['chk-1','chk-2','chk-3','chk-4'].forEach(id => localStorage.removeItem('motor-chk-' + id));
      syncChecks();
    }
    syncChecks();
    </script>
    """
    pages.append(("precall-checklist/", "开聊前 3 分钟必核 4 件事", "check", [
        ("chk-1", "1. 选定第一轮唯一痛点钩子"),
        ("chk-2", "2. 备好黑话二段式追问解释"),
        ("chk-3", "3. 守住不吹死数字与版本红线"),
        ("chk-4", "4. 锁定半天旁路 POC 最小动作"),
    ], ch14_body))

    return pages
