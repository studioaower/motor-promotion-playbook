#!/usr/bin/env python3
"""Chapters 01 - 06 rich editorial content matching ascend-kv-hub visual style."""
from site_theme import CHECK_SVG, chat_terminal


def get_pages_1():
    pages = []

    # =========================================================================
    # CH 01: 作战总览与切入决策树 (/)
    # =========================================================================
    ch01_body = f"""
    <div class="eyebrow">Chapter 01 · MindIE-Motor Field Promotion Playbook</div>
    <h1>MindIE-Motor 局点沟通与客户交流实战手册</h1>
    <p class="lead">
      面向昇腾大模型推理局点推广的实战作战库。告别生硬的“查岗填表式”长文刷屏——采用<strong>分 4~5 轮微信短句递进</strong>节奏，开口自然抛出原厂专业术语立住专家信任，被客户追问时立刻二段式降维讲透，并严守真机实测预期红线，绝不给自己挖复现不出来的坑。
    </p>

    <div class="chapter-box">
      <div class="cb-head"><span class="cb-dot"></span>实战沟通三大铁律 · 开口前先对齐节奏</div>
      <ul class="cb-list">
        <li>{CHECK_SVG}<span><strong>拆成 4~5 轮发短句，拒绝长文刷屏：</strong>第一条消息只认门问现状（3 句话内），等对方接话再顺着痛点抛 1 个钩子，像真人聊微信。</span></li>
        <li>{CHECK_SVG}<span><strong>先抛黑话立专业感，被追问再讲透：</strong>自然带上 <code>KV 亲和路由</code>、<code>大 EP</code>、<code>虚推探活</code> 立住原厂研发身份，配齐二段式通俗拆解随时接招。</span></li>
        <li>{CHECK_SVG}<span><strong>先给最轻切入台阶，不硬推全家桶：</strong>客户没 K8s 或不敢动存量 <code>vLLM</code> 时，直接亮出 <code>Coordinator Only</code> 纯 CPU 零侵入独立挂载。</span></li>
        <li>{CHECK_SVG}<span><strong>严禁拍胸脯报死数字，真机回放兜底：</strong>PPT 跑分仅作实验室上限参考，对外讲清生效前提与零收益禁区，一律落到现场真实流量旁路实测。</span></li>
      </ul>
    </div>

    <div class="metrics-row">
      <div class="metric-cell">
        <div class="metric-label">单次沟通节奏</div>
        <div class="metric-value">4–5 轮短句</div>
        <div class="metric-sub">每轮 ≤ 3 句话，一键连贯复制发微信</div>
      </div>
      <div class="metric-cell">
        <div class="metric-label">专业黑话弹药库</div>
        <div class="metric-value">11 组二段拆解</div>
        <div class="metric-sub">开口原话 + 工程定义 + 直白比喻</div>
      </div>
      <div class="metric-cell">
        <div class="metric-label">渐进部署阶梯</div>
        <div class="metric-value">3 档按需解耦</div>
        <div class="metric-sub">纯 CPU 独立挂载 / Docker / K8s 全托管</div>
      </div>
      <div class="metric-cell">
        <div class="metric-label">客户灵魂拷问</div>
        <div class="metric-value">12 道必考题</div>
        <div class="metric-sub">专业应答 + 通俗补刀 + 防翻车边界</div>
      </div>
    </div>

    <h2 id="decision-tree">1. 局点画像诊断与切入路线图</h2>
    <p>
      接触任何一个局点前，先按<strong>“是否已部署 Motor”</strong>与<strong>“客户底座环境约束”</strong>两条轴线对号入座，精准挑选今天第一轮沟通要抛的唯一抓手：
    </p>

    <figure class="diagram">
      <svg viewBox="0 0 780 340" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <filter id="ds1" x="-6%" y="-6%" width="114%" height="118%">
            <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#191918" flood-opacity="0.06"/>
          </filter>
          <linearGradient id="g-terra" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#FBF0EB"/><stop offset="100%" stop-color="#F6E2D8"/>
          </linearGradient>
          <linearGradient id="g-obs" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#252320"/><stop offset="100%" stop-color="#191816"/>
          </linearGradient>
          <linearGradient id="g-sage" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#EEF6F1"/><stop offset="100%" stop-color="#DFEFE6"/>
          </linearGradient>
          <marker id="ar-m" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 8 5 L 0 9 z" fill="#C96442"/>
          </marker>
          <marker id="ar-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 8 5 L 0 9 z" fill="#2F6F55"/>
          </marker>
        </defs>

        <!-- Entry Node -->
        <rect x="18" y="122" width="150" height="86" rx="12" fill="url(#g-obs)" stroke="#3D3934" stroke-width="1.2" filter="url(#ds1)"/>
        <text x="93" y="153" text-anchor="middle" font-size="13.5" font-weight="700" fill="#FAF9F5">第 1 轮接触局点</text>
        <text x="93" y="174" text-anchor="middle" font-size="11.2" fill="#D4CFC5">先问模型 / 架构 / 底座</text>
        <text x="93" y="193" text-anchor="middle" font-size="11" fill="#E89A7C">绝不一上来甩长文</text>

        <!-- Branch Top: Uninstalled -->
        <rect x="218" y="24" width="218" height="132" rx="12" fill="url(#g-terra)" stroke="#C96442" stroke-width="1.4" filter="url(#ds1)"/>
        <text x="327" y="50" text-anchor="middle" font-size="13.5" font-weight="700" fill="#9E482B">未部署局点（按底座给台阶）</text>
        <text x="327" y="74" text-anchor="middle" font-size="11.4" fill="#3D3C38">• 怕动存量 → Coordinator 纯 CPU</text>
        <text x="327" y="96" text-anchor="middle" font-size="11.4" fill="#3D3C38">• 物理机无 K8s → Docker Only</text>
        <text x="327" y="118" text-anchor="middle" font-size="11.4" fill="#3D3C38">• 标准 K8s 生产 → K8s 全托管</text>
        <text x="327" y="141" text-anchor="middle" font-size="11" font-weight="600" fill="#C96442">见 Ch 08 · 5 轮递进聊天剧本</text>

        <!-- Branch Bottom: Installed -->
        <rect x="218" y="184" width="218" height="132" rx="12" fill="url(#g-sage)" stroke="#2F6F55" stroke-width="1.3" filter="url(#ds1)"/>
        <text x="327" y="210" text-anchor="middle" font-size="13.5" font-weight="700" fill="#246A49">已部署老局点（体检与增效）</text>
        <text x="327" y="234" text-anchor="middle" font-size="11.4" fill="#3D3C38">• 主动送 user_config 参数避坑体检</text>
        <text x="327" y="256" text-anchor="middle" font-size="11.4" fill="#3D3C38">• 核查 KV 亲和 / 池化是否真生效</text>
        <text x="327" y="278" text-anchor="middle" font-size="11.4" fill="#3D3C38">• 补齐虚推快恢与 P/D 全链路 Trace</text>
        <text x="327" y="301" text-anchor="middle" font-size="11" font-weight="600" fill="#246A49">见 Ch 09 · 4 轮回访增效剧本</text>

        <!-- Right Targets: 3 Hooks -->
        <rect x="494" y="20" width="268" height="88" rx="12" fill="#FFFFFF" stroke="#D5CFC2" stroke-width="1.2" filter="url(#ds1)"/>
        <text x="628" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#191918">钩子 A · 多轮长文 / 混跑慢</text>
        <text x="628" y="67" text-anchor="middle" font-size="11.3" fill="#3D3C38">抛：KV 亲和路由 + 动态分桶 + 二级池化</text>
        <text x="628" y="87" text-anchor="middle" font-size="11" fill="#9E5B13">红线：单轮短请求不乱吹加速百分比</text>

        <rect x="494" y="126" width="268" height="88" rx="12" fill="#FFFFFF" stroke="#D5CFC2" stroke-width="1.2" filter="url(#ds1)"/>
        <text x="628" y="151" text-anchor="middle" font-size="13" font-weight="700" fill="#191918">钩子 B · 多机大 EP 掉卡停服久</text>
        <text x="628" y="173" text-anchor="middle" font-size="11.3" fill="#3D3C38">抛：空闲虚推探活 + 原地重拉 + 断点续推</text>
        <text x="628" y="193" text-anchor="middle" font-size="11" fill="#9E5B13">红线：高阶减卡快恢必先核对镜像版本</text>

        <rect x="494" y="232" width="268" height="88" rx="12" fill="#FFFFFF" stroke="#D5CFC2" stroke-width="1.2" filter="url(#ds1)"/>
        <text x="628" y="257" text-anchor="middle" font-size="13" font-weight="700" fill="#191918">钩子 C · 终极落点：半天旁路 POC</text>
        <text x="628" y="279" text-anchor="middle" font-size="11.3" fill="#3D3C38">不动现网容器 · 纯 CPU 独立挂载两组测试副本</text>
        <text x="628" y="299" text-anchor="middle" font-size="11" fill="#246A49">拿客户真实日志回放实测，以真机数据说话</text>

        <!-- Connectors -->
        <path d="M 168 148 L 192 148 L 192 90 L 214 90" fill="none" stroke="#C96442" stroke-width="1.6" marker-end="url(#ar-m)"/>
        <path d="M 168 182 L 192 182 L 192 250 L 214 250" fill="none" stroke="#2F6F55" stroke-width="1.6" marker-end="url(#ar-g)"/>
        <line x1="436" y1="64" x2="490" y2="64" stroke="#C96442" stroke-width="1.5" marker-end="url(#ar-m)"/>
        <line x1="436" y1="115" x2="490" y2="165" stroke="#C96442" stroke-width="1.5" marker-end="url(#ar-m)"/>
        <line x1="436" y1="250" x2="490" y2="274" stroke="#2F6F55" stroke-width="1.5" marker-end="url(#ar-g)"/>
      </svg>
      <figcaption><strong>图 1 · 局点切入与预期管理闭环：</strong>先分清未部署与已部署走不同聊天节奏，每次只挑最痛的 1 个技术钩子切入，最终收口到零停机的旁路真机回放验证。</figcaption>
    </figure>

    <h2 id="quick-cards">2. 六大核心作战模块直达</h2>
    <div class="card-grid">
      <a class="doc-card" href="./when-to-pitch/">
        <div>
          <div class="dc-kicker">痛点甄别 · 拒绝盲目硬推 (Ch 02)</div>
          <div class="dc-title">什么痛点闭眼推？两台 A2 有必要上吗？</div>
          <p class="dc-desc">辨析“单机极限裸 <code>tok/s</code>”与“达标有效吞吐（Goodput）”，拆解 5 大买单痛点信号、两台 A2 三种切法分水岭及双机 <code>1P1D</code> 摸底三问。</p>
        </div>
        <span class="dc-foot">查看局点甄别标准 →</span>
      </a>

      <a class="doc-card" href="./proxy-vs-coordinator/">
        <div>
          <div class="dc-kicker">平替利器 · 零改造进门 (Ch 11)</div>
          <div class="dc-title">对比社区自带 Proxy 脚本 &amp; 1 条命令原位平替</div>
          <p class="dc-desc">4 个纯大白话直白好处 + 源码级 5 维实话对比表，附 <code>python3 -m motor.coord</code> 原位替换命令与纯 CPU 容器零污染挂载做法。</p>
        </div>
        <span class="dc-foot">查看 1 条命令平替 →</span>
      </a>

      <a class="doc-card" href="./case-dsv4-1p1d/">
        <div>
          <div class="dc-kicker">实战案例拆解 · 8 机与双机对手盘 (Ch 12–13)</div>
          <div class="dc-title">8 机 4P4D MiniMax &amp; 双机裸 Docker DSV4 全案</div>
          <p class="dc-desc">涵盖 <code>MiniMax-M2.5-w8a8</code> 参数/EP 拆解与零基础介绍，以及双机 <code>1P1D</code> 坏 1 张卡两层兜底真相与两步走推全量纯 Docker 模式话术。</p>
        </div>
        <span class="dc-foot">进入真实案例全案 →</span>
      </a>

      <a class="doc-card" href="./jargon-dictionary/">
        <div>
          <div class="dc-kicker">专业气场 · 立住原厂研发专家感 (Ch 03–05)</div>
          <div class="dc-title">11 组专业黑话与客户追问二段式解释</div>
          <p class="dc-desc">涵盖 <code>PD 分离</code>、<code>KV 亲和</code>、<code>动态分桶</code>、<code>大 EP</code>、<code>虚推探活</code>、<code>断点续推</code>——给出开口原话 + 工程定义 + 一句话直白比喻。</p>
        </div>
        <span class="dc-foot">进入黑话词典 →</span>
      </a>

      <a class="doc-card" href="./anti-hype-premises/">
        <div>
          <div class="dc-kicker">预期管理 · 拒绝乱许诺翻车 (Ch 06–07)</div>
          <div class="dc-title">PPT 跑分真相、零收益禁区与避坑对照</div>
          <p class="dc-desc">拆解为什么实验室 30% 提速在单轮短请求或单实例真机上复现不出来，提供 5 组“挖坑吹牛满话 vs 留退路稳妥说法”红绿对照卡。</p>
        </div>
        <span class="dc-foot">查看防吹牛红线 →</span>
      </a>

      <a class="doc-card" href="./chat-new-site/">
        <div>
          <div class="dc-kicker">微信话术与答疑 · 像真人聊天推进 (Ch 08–10, 14–18)</div>
          <div class="dc-title">分 4~5 轮短句沟通剧本 &amp; 客户必考 12 问</div>
          <p class="dc-desc">彻底拆碎长篇大论，覆盖“未部署找一线 5 轮”“老局点回访 4 轮”“面客 3 次节奏”与四册必考题库，支持一键连贯复制发微信。</p>
        </div>
        <span class="dc-foot">复制分轮次话术 →</span>
      </a>
    </div>

    <h2 id="chapter-map">3. 全手册 18 章完整目录一览</h2>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>章节</th><th>主题模块</th><th>定位标签</th><th>解决的实战问题</th></tr>
        </thead>
        <tbody>
          <tr><td><a href="./when-to-pitch/"><strong>Ch 02 · 什么痛点该推 &amp; 双机 A2 分水岭</strong></a></td><td>入门与甄别</td><td><span class="status"><span class="dot dot-red"></span>打单先看</span></td><td>分清裸算力 <code>tok/s</code> 与达标有效吞吐，掌握 5 大痛点信号与双机 <code>1P1D</code> 摸底三问。</td></tr>
          <tr><td><a href="./positioning/"><strong>Ch 03 · Motor 定位与三档装法</strong></a></td><td>一、概念与黑话</td><td><span class="status"><span class="dot dot-blue"></span>基础必读</span></td><td>1 分钟讲清 Motor 和原生 <code>vLLM</code> 的关系，以及轻/中/重三档部署边界。</td></tr>
          <tr><td><a href="./jargon-dictionary/"><strong>Ch 04 · 11 组专业黑话与追问拆解</strong></a></td><td>一、概念与黑话</td><td><span class="status"><span class="dot dot-purple"></span>高频速查</span></td><td>先抛黑话显得专业，客户一问立刻用“工程定义 + 通俗拆解”接住。</td></tr>
          <tr><td><a href="./large-ep/"><strong>Ch 05 · 大 EP 深度拆解与切入痛点</strong></a></td><td>一、概念与黑话</td><td><span class="status"><span class="dot dot-blue"></span>打单利器</span></td><td>讲透 671B / 235B 为什么要上多机大 EP，以及大 EP 三大生产脆弱点。</td></tr>
          <tr><td><a href="./anti-hype-premises/"><strong>Ch 06 · 真机生效前提与零收益禁区</strong></a></td><td>二、防吹牛红线</td><td><span class="status"><span class="dot dot-amber"></span>防翻车核心</span></td><td>摸清实验室跑分背景、4 类复现失败根因与各特性的零收益禁区。</td></tr>
          <tr><td><a href="./safe-phrasing/"><strong>Ch 07 · 挖坑满话 vs 留退路稳妥话</strong></a></td><td>二、防吹牛红线</td><td><span class="status"><span class="dot dot-red"></span>开口前必看</span></td><td>5 组红绿正反话术对照，把死数字承诺换成稳健的原厂工程表达。</td></tr>
          <tr><td><a href="./chat-new-site/"><strong>Ch 08 · 未部署局点：找一线 5 轮聊天</strong></a></td><td>三、分轮次剧本</td><td><span class="status"><span class="dot dot-green"></span>可直接复制</span></td><td>从认门破冰、按痛点三选一抛钩子到锁小动作的 5 轮短消息。</td></tr>
          <tr><td><a href="./chat-existing-site/"><strong>Ch 09 · 已部署老局点：4 轮回访体检</strong></a></td><td>三、分轮次剧本</td><td><span class="status"><span class="dot dot-green"></span>可直接复制</span></td><td>以赠送 <code>user_config</code> 参数避坑体检切入，自然摸清线上体验与二期诉求。</td></tr>
          <tr><td><a href="./customer-cadence/"><strong>Ch 10 · 直接面对客户：3 次接触节奏</strong></a></td><td>三、分轮次剧本</td><td><span class="status"><span class="dot dot-green"></span>上会指南</span></td><td>前 10 分钟三问摸底 → 只讲命中的 1~2 个机制 → 推半天旁路回放 POC。</td></tr>
          <tr><td><a href="./proxy-vs-coordinator/"><strong>Ch 11 · 对比社区 Proxy 与 1 条命令平替</strong></a></td><td>四、实战案例</td><td><span class="status"><span class="dot dot-green"></span>零改造替换</span></td><td>大白话 4 大好处 + 源码级 5 维对比 + <code>python3 -m motor.coord</code> 原位替换命令。</td></tr>
          <tr><td><a href="./case-minimax-4p4d/"><strong>Ch 12 · 案例一：8 机 4P4D 跑 MiniMax</strong></a></td><td>四、实战案例</td><td><span class="status"><span class="dot dot-blue"></span>黄金大局点</span></td><td><code>MiniMax-M2.5-w8a8</code> 229B MoE 参数/EP 拆解、5 大痛点与零基础两版极简介绍。</td></tr>
          <tr><td><a href="./case-dsv4-1p1d/"><strong>Ch 13 · 案例二：双机 1P1D 平替与推全量</strong></a></td><td>四、实战案例</td><td><span class="status"><span class="dot dot-amber"></span>裸 Docker 攻坚</span></td><td>避开 3 个推销雷区、坏 1 张卡两层兜底源码真相、两步走推免 K8s 纯 Docker 全量版。</td></tr>
          <tr><td><a href="./qa-architecture/"><strong>Ch 14–17 · 客户常见疑问四册题库</strong></a></td><td>五、客户问答库</td><td><span class="status"><span class="dot dot-purple"></span>全场景答疑</span></td><td>覆盖 Nginx 对比、无 K8s、单轮收益、池化红线、大 EP 快恢、HPA 与 Trace。</td></tr>
          <tr><td><a href="./precall-checklist/"><strong>Ch 18 · 开聊前 3 分钟摸底核对单</strong></a></td><td>六、准备清单</td><td><span class="status"><span class="dot dot-blue"></span>交互打勾</span></td><td>每次发消息或进会前 3 分钟打勾自检 4 件事。</td></tr>
        </tbody>
      </table>
    </div>
    """
    pages.append(("", "作战总览与切入决策树", "home", [
        ("decision-tree", "1. 局点画像与切入路线图"),
        ("quick-cards", "2. 六大作战模块直达"),
        ("chapter-map", "3. 全手册 18 章目录一览"),
    ], ch01_body))

    # =========================================================================
    # CH 02: Motor 核心定位与三档装法 (positioning/)
    # =========================================================================
    ch02_body = f"""
    <div class="eyebrow">Chapter 03 · 核心概念与三档装法</div>
    <h1>Motor 核心定位与三档解耦部署模式</h1>
    <p class="lead">
      很多一线和客户一听“推广新组件”就抵触，往往是因为误以为 Motor 要替换他们现有的推理引擎，或者必须重装整套 K8s + MindCluster。先把<strong>“不换引擎做调度管控”</strong>和<strong>“轻、中、重三档按需接入”</strong>讲明白，阻力当场消掉一大半。
    </p>

    <h2 id="positioning">1. 一句话定位：它和原生 vLLM / SGLang 是什么关系？</h2>
    <p>
      <strong>MindIE-Motor 是面向昇腾生态的引擎解耦型推理服务化层</strong>——向下零侵入纳管开源社区原生 <code>vLLM</code> / <code>SGLang</code> 实例，向上暴露标准 OpenAI / Anthropic 接口。
    </p>
    <div class="note">
      <div class="note-title">客户追问“你们跟直接跑 vLLM 有啥区别？”时的通俗比喻</div>
      如果把昇腾 NPU 卡比作后厨<strong>灶台</strong>，原生 <code>vLLM / SGLang</code> 是在灶台前炒菜的<strong>厨师</strong>；Motor <strong>不替换厨师</strong>，而是站在前厅和后厨之间的<strong>“智能派单领班 + 设备巡检员”</strong>：<br/>
      ① 只有一两张卡跑 Demo 时，厨师自己接单就够了；<br/>
      ② 一旦上了多台机器、几十张卡高并发，领班负责把多轮请求派给手头有半成品备菜（历史 <code>KV Cache</code>）的厨师、把满汉全席大单和一碗面小单分道排队（<code>动态分桶</code>）、发现哪个灶台静默熄火（<code>假活</code>）立刻切走流量并自动重拉进程。
    </div>

    <h2 id="three-modes">2. 轻、中、重三档解耦装法（切忌上来强推全家桶）</h2>
    <p>
      新版 Motor 已经把<strong>平台部署适配层</strong>与<strong>核心业务运行域</strong>彻底拆开。面对不同底座约束的客户，按下面三档精准递台阶：
    </p>

    <figure class="diagram">
      <svg viewBox="0 0 780 286" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <filter id="ds2" x="-5%" y="-5%" width="112%" height="116%">
            <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#191918" flood-opacity="0.06"/>
          </filter>
        </defs>
        <!-- Tier 1: Coordinator Only -->
        <rect x="14" y="16" width="236" height="252" rx="14" fill="#EEF6F1" stroke="#2F6F55" stroke-width="1.4" filter="url(#ds2)"/>
        <rect x="28" y="30" width="116" height="22" rx="11" fill="#2F6F55"/>
        <text x="86" y="45" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">最轻切入 · 零侵入</text>
        <text x="132" y="76" text-anchor="middle" font-size="14.5" font-weight="700" fill="#191918">1. Coordinator Only</text>
        <text x="132" y="96" text-anchor="middle" font-size="11.5" fill="#246A49">纯 CPU 独立进程挂载</text>
        <rect x="30" y="112" width="204" height="58" rx="9" fill="#FFFFFF" stroke="#C7E2D4"/>
        <text x="132" y="135" text-anchor="middle" font-size="11.5" font-weight="600" fill="#191918">无需 K8s · 无 ETCD · 无 Controller</text>
        <text x="132" y="155" text-anchor="middle" font-size="11.2" fill="#6B6860">存量 vLLM 容器一行配置不改</text>
        <text x="34" y="194" font-size="11.4" fill="#3D3C38">✓ PD 路由 / KV 亲和 / 长短分桶</text>
        <text x="34" y="216" font-size="11.4" fill="#3D3C38">✓ 请求级健康探活与熔断摘流</text>
        <text x="34" y="238" font-size="11.2" fill="#9E5B13">✗ 不代管对端容器重启与 K8s 扩缩</text>

        <!-- Tier 2: Docker Only -->
        <rect x="272" y="16" width="236" height="252" rx="14" fill="#FFFFFF" stroke="#D5CFC2" stroke-width="1.3" filter="url(#ds2)"/>
        <rect x="286" y="30" width="116" height="22" rx="11" fill="#6B6860"/>
        <text x="344" y="45" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">中间档 · 无 K8s 环境</text>
        <text x="390" y="76" text-anchor="middle" font-size="14.5" font-weight="700" fill="#191918">2. Docker Only 部署</text>
        <text x="390" y="96" text-anchor="middle" font-size="11.5" fill="#6B6860">裸物理机容器完整管控</text>
        <rect x="288" y="112" width="204" height="58" rx="9" fill="#FAF9F5" stroke="#E6E2D8"/>
        <text x="390" y="135" text-anchor="middle" font-size="11.5" font-weight="600" fill="#191918">docker_deploy.py 宿主机直启</text>
        <text x="390" y="155" text-anchor="middle" font-size="11.2" fill="#6B6860">含 Controller + NodeManager</text>
        <text x="292" y="194" font-size="11.4" fill="#3D3C38">✓ 完整 PD/EPD + 二级 KV 池化</text>
        <text x="292" y="216" font-size="11.4" fill="#3D3C38">✓ 空闲虚推抓假死 + 引擎原地重拉</text>
        <text x="292" y="238" font-size="11.2" fill="#9E5B13">✗ 无 K8s 硬件 Watch 与自动扩缩</text>

        <!-- Tier 3: K8s Managed -->
        <rect x="530" y="16" width="236" height="252" rx="14" fill="#FBF0EB" stroke="#C96442" stroke-width="1.5" filter="url(#ds2)"/>
        <rect x="544" y="30" width="124" height="22" rx="11" fill="#C96442"/>
        <text x="606" y="45" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">生产终态 · 全栈自动化</text>
        <text x="648" y="76" text-anchor="middle" font-size="14.5" font-weight="700" fill="#9E482B">3. K8s 全托管部署</text>
        <text x="648" y="96" text-anchor="middle" font-size="11.5" fill="#9E482B">K8s + MindCluster 协同</text>
        <rect x="546" y="112" width="204" height="58" rx="9" fill="#FFFFFF" stroke="#EBC4B5"/>
        <text x="648" y="135" text-anchor="middle" font-size="11.5" font-weight="600" fill="#191918">deploy.py 一键编排主备与池化</text>
        <text x="648" y="155" text-anchor="middle" font-size="11.2" fill="#6B6860">ETCD 租约热备 + 硬件事件联动</text>
        <text x="550" y="194" font-size="11.4" fill="#3D3C38">✓ 全量调度 + 池化 + 缩容 KV 迁移</text>
        <text x="550" y="216" font-size="11.4" fill="#3D3C38">✓ 分级软硬协同 RAS（减卡/重调度）</text>
        <text x="550" y="238" font-size="11.4" fill="#246A49">✓ 基于 SLO 零先验动态 P/D 扩缩</text>
      </svg>
      <figcaption><strong>图 2 · 三种部署模式能力边界对比：</strong>先用左一 <code>Coordinator Only</code> 打消客户对“改底座”的恐惧，跑出实测收益后再平滑过渡到完整托管态。切记向客户讲清楚每档的能力边界，不要把全托管的高阶 RAS 误吹成纯 CPU 独立模式的能力。</figcaption>
    </figure>

    <h2 id="four-pillars">3. 解决生产落地的四大核心问题域</h2>
    <div class="blind-grid">
      <div class="blind-card">
        <div class="blind-eyebrow">Pillar 01 · 请求面智能调度</div>
        <h3 class="blind-title">省掉重复 Prefill，消除长短请求互堵</h3>
        <p class="blind-desc">通过 <code>KV Conductor</code> 追踪各卡显存与 <code>MemCache / Mooncake</code> 共享池前缀块做<strong>负载加权亲和路由</strong>，配合注意力二次代价<strong>长短动态分桶</strong>，专门治理多轮长文与混跑排队。</p>
      </div>
      <div class="blind-card is-fault">
        <div class="blind-eyebrow">Pillar 02 · 软硬协同分级 RAS</div>
        <h3 class="blind-title">揪出静默假死，收敛大集群故障停服半径</h3>
        <p class="blind-desc">融合心跳、健康轮询、硬件监听与<strong>空闲虚推算力核验</strong>抓假活；按由轻到重顺序执行原地快恢、配套版本弹性减卡、容器内进程重拉与流式 <strong>断点 Token 续推</strong>。</p>
      </div>
      <div class="blind-card is-scale">
        <div class="blind-eyebrow">Pillar 03 · SLO 零先验动态扩缩</div>
        <h3 class="blind-title">按实时容量联合配比 P/D，零中断摘流缩容</h3>
        <p class="blind-desc">在共享卡池 K8s 潮汐场景下，免离线压测每 3 秒在线校准容量、120 秒防毛刺抖动；缩容前经 <code>Drain Gate</code> 确认双侧在途归零再回收 Pod，兼容 K8s HPA。</p>
      </div>
      <div class="blind-card is-silent">
        <div class="blind-eyebrow">Pillar 04 · 全链路白盒可观测</div>
        <h3 class="blind-title">10 秒定界慢在 Prefill 还是 Decode</h3>
        <p class="blind-desc">原生兼容 <code>Prometheus + OpenTelemetry</code>，提供 DP/实例/服务三层指标聚合，每条请求生成独立调用链 Trace（直看所落 P/D Pod IP 与分段耗时）及 KV 池水位诊断台。</p>
      </div>
    </div>
    """
    pages.append(("positioning/", "Motor 定位与三档装法", "dict", [
        ("positioning", "1. 它和原生 vLLM 是什么关系"),
        ("three-modes", "2. 轻/中/重三档解耦装法"),
        ("four-pillars", "3. 四大核心能力域"),
    ], ch02_body))

    # =========================================================================
    # CH 03: 11 组专业黑话与追问二段式解释词典 (jargon-dictionary/)
    # =========================================================================
    terms = [
        ("TERM-01", "sched", "调度与时延", "TTFT 与 TPOT（首字时延 / 步间吐字耗时）",
         "主要帮咱们压降长上下文场景的 <span class='hl-key'>TTFT</span>，同时稳住高并发下的 <span class='hl-key'>TPOT</span> 不劣化。",
         "<code>TTFT</code>（Time To First Token）是请求发出到首个 Token 返回的预填充与排队总耗时；<code>TPOT</code>（Time Per Output Token）是解码阶段每生成下一个 Token 的平均步间间隔。",
         "简单讲，<code>TTFT</code> 决定了用户点下发送后要<strong>干等几秒才蹦出第一个字</strong>；<code>TPOT</code> 决定了后面<strong>一个字接一个字往外吐得流不流畅、卡不卡肉眼</strong>。"),
        ("TERM-02", "sched", "调度与时延", "长短请求动态分桶（Dynamic Bucketing）",
         "长短混跑流量下我们会开启 <span class='hl-key'>长短请求动态分桶</span>，消除超长序列对短请求的队头阻塞。",
         "Coordinator 基于输入序列注意力计算的二次代价模型 <code>cost(q,a)</code> 估算真实计算负载，将高代价长序列与轻负载短请求隔离分流或按配额限流。",
         "就像高速收费站把大货车和小客车分道放行——不让前面一条几万字的长文档阅读任务，把后面几十个只问一句话的用户全堵死在队列里。"),
        ("TERM-03", "sched", "调度与时延", "Decode 为中心直通调度",
         "针对共享池超高命中请求，支持跳过 Prefill 节点走 <span class='hl-key'>Decode 直通调度</span>。",
         "当调度层判定输入前缀在共享 KV 池中命中率极高时，不再绕道 Prefill 实例计算并跨网搬运 KV，直接路由至 Decode 实例从池中拉取 KV 开始自回归解码。",
         "相当于省掉了在 Prefill 节点排队和二次跨机倒腾数据的中间过手环节。"),
        ("TERM-04", "cache", "缓存与并行", "PD 分离（Prefill-Decode Disaggregation）",
         "多机高并发规模下建议采用 <span class='hl-key'>PD 分离架构</span>，把计算密集型和访存密集型阶段彻底解耦。",
         "将大模型推理拆分为专职并行处理输入 Prompt 的 Prefill 实例组，与专职逐 Token 自回归生成的 Decode 实例组，中间通过高速互联传递 KV Cache。",
         "读几万字长题极吃算力火力，逐字写答案极吃显存带宽；混在一张卡上时，新进一个长文档就会把正在吐字的老用户卡顿一下，拆给两拨专卡各干各的，两边吞吐和体验都能稳住。"),
        ("TERM-05", "cache", "缓存与并行", "二级 KV 池化（MemCache / Mooncake / UCM）",
         "通过挂载 <span class='hl-key'>MemCache 或 Mooncake 二级 KV 池化</span>，把单卡 HBM 溢出的热前缀卸载到主机大内存共享池。",
         "在 NPU 卡载显存（L1 HBM）之下构建跨节点共享的主机 DRAM / SSD 缓存池（L2/L3），显存淘汰的历史 KV Block 自动 Offload 至池中供全集群实例拉回复用。",
         "显卡显存太贵太小，多轮对话并发一高，刚算完的上文草稿就被挤掉了；借用服务器便宜的大内存建个共享草稿池，下一轮追问直接从内存捞回来接着算，不用重头读一遍全文。"),
        ("TERM-06", "cache", "缓存与并行", "KV 亲和调度（KV Conductor 全局前缀索引）",
         "入口结合 <span class='hl-key'>KV Conductor 全局前缀树</span> 做负载加权的 <span class='hl-key'>KV 亲和路由</span>。",
         "<code>KV Conductor</code> 实时订阅各引擎实例与共享池的 ZMQ 块增删事件维护全局前缀分布；Coordinator 综合评估各节点的缓存命中收益与实时排队负载选出最优节点。",
         "既优先把多轮对话派给“手里已经有上文草稿”的机器省算力，又会看一眼那台机器忙不忙，防止所有请求死脑筋全挤爆同一台热点卡。"),
        ("TERM-07", "cache", "缓存与并行", "大 EP（大规模专家并行，Large-Scale EP）",
         "跑 DeepSeek 671B 或 Qwen3-235B 这类 MoE 模型，生产高吞吐一般要上多机 <span class='hl-key'>DP + 大 EP</span>。",
         "将 MoE 模型的数百个路由专家跨多机切分至 16~128 张 NPU 卡驻留，配合多路 DP（数据并行）在每层通过跨卡 <code>All-to-All</code> 通信完成 Token 分发（Dispatch）与聚合（Combine）。",
         "64 张卡拼成一个超大团队合跑一个巨无霸模型，每张卡只存四五个专家，省出大把显存装用户上下文，单卡并发吞吐比传统两机硬拼（跨机 TP）高得多。"),
        ("TERM-08", "ras", "高可用与部署", "空闲虚推探活（Virtual Inference 防假活）",
         "除了常规心跳探针，NodeManager 会在空闲期做 <span class='hl-key'>低载虚推 + 算力利用率核验</span> 来抓静默假死。",
         "守护代理在实例低负载窗口发送极轻量探测推理请求，并结合底层 NPU AI Cube 利用率核验计算链路是否真实响应，超时死锁立即上报隔离摘流。",
         "现网最怕 Web 端口还通、但底层显卡已经通信死锁不干活（俗称“假活”），普通网关查不出来还会继续往黑洞里派单；发一道真实微测试题验算力，就能把假死卡秒级揪出来。"),
        ("TERM-09", "ras", "高可用与部署", "EngineRelaunch 原地重拉与弹性 EP 减卡",
         "故障自愈走分级阶梯策略，优先执行容器内 <span class='hl-key'>EngineRelaunch 原地重拉</span> 或配套版本下的 <span class='hl-key'>弹性 EP 缩容</span>。",
         "引擎异常退出时保持 K8s Pod 与容器不动，由本地代理直接重启推理进程免去镜像重拉；特定配套版本下遇单张 NPU 硬件故障，可隔离坏卡在线重建通信组（如 EP16→EP15）降格保活。",
         "核心目的就是<strong>别动不动把几十张卡的大实例全删了从头拉镜像读权重</strong>，把动辄二三十分钟的人工重拉停服压缩到分钟级（注：弹性减卡需先核现场镜像版本）。"),
        ("TERM-10", "ras", "高可用与部署", "流式断点 Token 续推",
         "流式生成中途若后端实例异常断连，Coordinator 支持透明执行 <span class='hl-key'>断点 Token 续推</span>。",
         "调度入口实时缓存流式请求已吐出的 Token 序列；当后端引擎中途崩溃时，自动将“原始输入 + 已生成前缀”拼接重调度至健康实例继续往后解码。",
         "回答到一半后台机器突然挂了，前端用户屏幕不会报错中断，系统在后台悄悄换台好机器顺着刚才吐完的半截话接着往下答完。"),
        ("TERM-11", "ras", "高可用与部署", "Coordinator Only 纯 CPU 独立挂载",
         "现场如果不方便动 K8s 底座，可以先用 <span class='hl-key'>Coordinator Only 纯 CPU 独立模式</span> 零侵入接入。",
         "完全剥离 K8s、MindCluster、ETCD 与 Controller 控制面依赖，仅在普通 CPU 节点启动调度进程，通过启动参数或 API 直接纳管存量原生 <code>vLLM / SGLang</code> 实例。",
         "客户原本跑得好好的推理容器一行都不用改，只在前面挂一个纯 CPU 轻量入口，半天就能把智能路由、分桶和故障摘流试起来。"),
    ]

    term_cards_html = []
    for tid, cat, cat_lbl, title, opener_hl, eng_def, plain_def in terms:
        raw_opener = opener_hl.replace("<span class='hl-key'>", "").replace("</span>", "")
        term_cards_html.append(f"""
        <details class="bug-card" id="{tid.lower()}" data-cat="{cat}" open>
          <summary>
            <div class="bc-sum-main">
              <div class="bc-top-meta">
                <span class="bc-id">{tid}</span>
                <span class="sev-pill is-purple">{cat_lbl}</span>
              </div>
              <h3 class="bc-title">{title}</h3>
            </div>
            <span class="bc-chev">收起/展开</span>
          </summary>
          <div class="bc-body">
            {chat_terminal("🎙️ 第一步：开口怎么抛（立住原厂专家感）", raw_opener, opener_hl)}
            <div class="bs-pair">
              <div class="bs-box is-fix">
                <span class="bs-head">🔧 第二步（对技术负责人）：一句话工程定义</span>
                {eng_def}
              </div>
              <div class="bs-box is-purple">
                <span class="bs-head">💬 第二步（对项目经理/业务/运维）：直白降维拆解</span>
                {plain_def}
              </div>
            </div>
          </div>
        </details>
        """)

    ch03_body = f"""
    <div class="eyebrow">Chapter 04 · 专业气场与降维解释</div>
    <h1>11 组专业黑话立气场 &amp; 客户追问二段式解释词典</h1>
    <p class="lead">
      跟一线或客户交流，一上来全讲大白话会显得不够原厂专业，全飙内部缩写又容易把客户聊懵。最稳的打法是：<strong>第一句自然抛出精准专业词立住专家气场；对方如果点头就直接同频深聊，对方一旦追问“这个具体是啥意思”，立刻掏出【工程定义 + 直白比喻】二段式接住。</strong>
    </p>

    <h2 id="term-list">按领域筛选高频黑话（共 11 组）</h2>
    <div class="tabs">
      <button type="button" class="tab-btn filter-tab active" onclick="filterCards('all', this)">全部术语 (11)</button>
      <button type="button" class="tab-btn filter-tab" onclick="filterCards('sched', this)">调度与时延 (3)</button>
      <button type="button" class="tab-btn filter-tab" onclick="filterCards('cache', this)">缓存与并行 (4)</button>
      <button type="button" class="tab-btn filter-tab" onclick="filterCards('ras', this)">高可用与轻量部署 (4)</button>
      <button type="button" class="tab-btn" style="margin-left:auto" onclick="toggleAllDetails(false)">全部折叠</button>
      <button type="button" class="tab-btn" onclick="toggleAllDetails(true)">全部展开</button>
    </div>

    {"".join(term_cards_html)}
    """
    pages.append(("jargon-dictionary/", "11 组专业黑话与追问拆解", "dict", [
        ("term-list", "11 组黑话按领域筛选"),
        ("term-01", "TERM-01~03 调度与时延"),
        ("term-04", "TERM-04~07 缓存与大 EP"),
        ("term-08", "TERM-08~11 高可用与部署"),
    ], ch03_body))

    # =========================================================================
    # CH 04: 大 EP 深度拆解与切入痛点 (large-ep/)
    # =========================================================================
    ep_pitch_raw = (
        "咱们现场如果准备上 DeepSeek 671B 或 Qwen3-235B 的多机大 EP（比如 EP16 / EP32 / EP64），吞吐确实能拉上去，但生产运维一般最头疼两件事：\n"
        "一是几十张卡绑在一个 All-to-All 通信域里，单卡异常或静默假死容易连坐整组卡死，人工删掉重拉加载几百 GB 权重得停服二三十分钟；\n"
        "二是单个 DP 进了一条超长请求，其他几十张卡每层同步都得干等它。\n\n"
        "Motor 针对大 EP 专门做了入口长短请求分桶防慢请求拖垮全组，底层配了空闲虚推抓假活、Engine 原地重拉和断点 Token 续推。客户如果正在测多机大 EP，我们可以带现成典型配置配合你们一起看下高可用方案。"
    )
    ch04_body = f"""
    <div class="eyebrow">Chapter 05 · MoE 超大模型黄金切入点</div>
    <h1>“大 EP”深度拆解：为什么客户一上大 EP 就离不开 Motor？</h1>
    <p class="lead">
      在推广 DeepSeek-V3 / R1（671B）、DeepSeek-V4、Qwen3-235B-A22B 等主流 <strong>MoE（混合专家）超大模型</strong>时，<code>大 EP</code> 是出现频率最高的技术词。吃透它的原理和生产脆弱点，你就能瞬间抓住大集群客户最痛的命门。
    </p>

    <div class="metrics-row">
      <div class="metric-cell">
        <div class="metric-label">典型适用模型</div>
        <div class="metric-value">MoE 超大模型</div>
        <div class="metric-sub">DeepSeek 671B (256 专家) · Qwen3-235B</div>
      </div>
      <div class="metric-cell">
        <div class="metric-label">常见大 EP 规格</div>
        <div class="metric-value">EP16 – EP128</div>
        <div class="metric-sub">跨 2~16 台服务器拼成单一推理实例</div>
      </div>
      <div class="metric-cell">
        <div class="metric-label">核心硬件收益</div>
        <div class="metric-value">释放海量 HBM</div>
        <div class="metric-sub">单卡只存少量专家，显存全留给 KV 并发</div>
      </div>
      <div class="metric-cell">
        <div class="metric-label">头号运维痛点</div>
        <div class="metric-value">1 卡坏 · 全组陪葬</div>
        <div class="metric-sub">All-to-All 强同步域，正是 Motor 切入点</div>
      </div>
    </div>

    <h2 id="what-is-ep">1. 一分钟讲透：什么是 EP、小 EP 与“大 EP”？</h2>
    <ul>
      <li><strong>MoE 稀疏激活特性</strong>：比如 DeepSeek-671B 总共有 <strong>256 个路由专家（Routed Experts）</strong>，但每生成一个 Token 其实只激活其中 8 个专家，并非所有权重都参与运算。</li>
      <li><strong>小 EP vs 大 EP</strong>：单机 8 卡内切分叫小 EP（<code>EP8</code>，每卡装 32 个专家）；跨多台机器组建 <strong>16 卡、32 卡、64 卡甚至 128 卡</strong>的分布式实例就叫 <strong>大 EP</strong>（例如 <code>EP64</code> 每张卡只驻留 4 个专家权重）。</li>
      <li><strong>为什么高并发生产非用大 EP 不可？</strong> ① 单卡专家权重摊薄到 <code>1/64</code>，省出几十 GB HBM 显存全用来装用户 KV Cache，并发 Batch 拉大数倍；② 多路 <code>DP</code> 请求通过跨卡 <code>All-to-All</code> 把激活发给对应专家卡攒成大 Batch 一次算完，显著打破 Decode 读权重带宽瓶颈，正好吃满昇腾 A3 / A5 超节点高速互联红利。</li>
    </ul>

    <figure class="diagram">
      <svg viewBox="0 0 780 300" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <filter id="ds4" x="-5%" y="-5%" width="112%" height="116%">
            <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#191918" flood-opacity="0.06"/>
          </filter>
        </defs>
        <!-- Left: Native Pain -->
        <rect x="16" y="20" width="350" height="260" rx="14" fill="#FDF1F0" stroke="#F5C7C3" stroke-width="1.4" filter="url(#ds4)"/>
        <text x="191" y="48" text-anchor="middle" font-size="14" font-weight="700" fill="#B8372F">裸跑原生引擎大 EP（如 8 机 64 卡 EP64）</text>
        <rect x="34" y="66" width="314" height="58" rx="9" fill="#FFFFFF" stroke="#F5C7C3"/>
        <text x="191" y="88" text-anchor="middle" font-size="12.2" font-weight="700" fill="#B8372F">痛点 ①：坏 1 张卡，63 张好卡全陪葬</text>
        <text x="191" y="109" text-anchor="middle" font-size="11.2" fill="#3D3C38">每层 All-to-All 强同步，1 卡假死整组停摆 20~30 分钟</text>

        <rect x="34" y="136" width="314" height="58" rx="9" fill="#FFFFFF" stroke="#F5C7C3"/>
        <text x="191" y="158" text-anchor="middle" font-size="12.2" font-weight="700" fill="#B8372F">痛点 ②：木桶效应（1 条长请求拖慢全组）</text>
        <text x="191" y="179" text-anchor="middle" font-size="11.2" fill="#3D3C38">某 1 个 DP 分到 128K 大单，其余 63 卡每层屏障干等</text>

        <rect x="34" y="206" width="314" height="58" rx="9" fill="#FFFFFF" stroke="#F5C7C3"/>
        <text x="191" y="228" text-anchor="middle" font-size="12.2" font-weight="700" fill="#B8372F">痛点 ③：多机手工编排 Rank 极易出错</text>
        <text x="191" y="249" text-anchor="middle" font-size="11.2" fill="#3D3C38">跨 8 台机器对齐主从 IP 与 DP/EP 编号，重启难自愈</text>

        <!-- Right: Motor Solution -->
        <rect x="414" y="20" width="350" height="260" rx="14" fill="#EEF7F2" stroke="#C0E2D0" stroke-width="1.4" filter="url(#ds4)"/>
        <text x="589" y="48" text-anchor="middle" font-size="14" font-weight="700" fill="#246A49">叠加 MindIE-Motor 服务化护航后</text>
        <rect x="432" y="66" width="314" height="58" rx="9" fill="#FFFFFF" stroke="#C0E2D0"/>
        <text x="589" y="88" text-anchor="middle" font-size="12.2" font-weight="700" fill="#246A49">解法 ①：虚推抓假活 + 分级快恢 + 断点续推</text>
        <text x="589" y="109" text-anchor="middle" font-size="11.2" fill="#3D3C38">空闲虚推秒摘流 · 原地重拉免拉镜像 · 配套版本减卡保活</text>

        <rect x="432" y="136" width="314" height="58" rx="9" fill="#FFFFFF" stroke="#C0E2D0"/>
        <text x="589" y="158" text-anchor="middle" font-size="12.2" font-weight="700" fill="#246A49">解法 ②：入口动态分桶 + DP 负载均衡 + KV 亲和</text>
        <text x="589" y="179" text-anchor="middle" font-size="11.2" fill="#3D3C38">按计算代价把长短请求隔离分流，消除单 DP 过载拖累</text>

        <rect x="432" y="206" width="314" height="58" rx="9" fill="#FFFFFF" stroke="#C0E2D0"/>
        <text x="589" y="228" text-anchor="middle" font-size="12.2" font-weight="700" fill="#246A49">解法 ③：注册式自动组网与重启自动归队</text>
        <text x="589" y="249" text-anchor="middle" font-size="11.2" fill="#3D3C38">Controller 自动分配 Rank 一键拉起，Pod 重建自动重组装</text>

        <!-- Center Arrow -->
        <text x="390" y="156" text-anchor="middle" font-size="22" font-weight="700" fill="#C96442">⇒</text>
      </svg>
      <figcaption><strong>图 3 · 大 EP 生产三大痛点与 Motor 能力逐一映射：</strong>跟大集群客户交流时，不需要空谈框架概念，直接问对方“64 卡跑大 EP 时遇到单卡假死或慢请求拖全组你们现在怎么处理”，对方立刻就能听进去。</figcaption>
    </figure>

    <h2 id="ep-pitch">2. 遇到测大 EP 局点时的切入话术（可直接复制）</h2>
    {chat_terminal("大 EP 场景专属切入话术（发给正在测 DeepSeek / Qwen3 多机的接口人或客户）", ep_pitch_raw)}

    <details class="sub-anatomy" open>
      <summary>客户如果反问：“我们用两台机器开传统 TP（张量并行）也能跑起来，为啥非要折腾大 EP？”</summary>
      <p><strong>专业回答：</strong>跨机大 TP 每层都要对完整激活张量做高频跨机 <code>AllReduce</code>，跨机通信墙严重，且单卡冗余权重高、留给 KV Cache 的显存极少，并发一拉高 <code>TPOT</code> 就急剧劣化。两机 TP 适合低并发跑通功能，高并发生产要压低单 Token 成本必须走 <code>DP + 大 EP</code>，而 Motor 正好把大 EP 难运维的短板补齐了。</p>
    </details>
    """
    pages.append(("large-ep/", "大 EP 深度拆解与切入痛点", "dict", [
        ("what-is-ep", "1. 什么是大 EP 与核心收益"),
        ("ep-pitch", "2. 大 EP 专属切入话术与追问"),
    ], ch04_body))

    # =========================================================================
    # CH 05: PPT 跑分真相与零收益禁区 (anti-hype-premises/)
    # =========================================================================
    ch05_body = f"""
    <div class="eyebrow">Chapter 06 · 预期管理与真机红线</div>
    <h1>PPT 跑分真相：各特性真机生效前提与“零收益”禁区</h1>
    <p class="lead">
      你之前担心的“吹出去的收益在客户真机上完全复现不出来怎么办”是最核心的实战风险。内部宣讲 PPT 里的百分比（如 <code>TTFT 降 28%</code>、<code>混跑降 34%</code>、<code>MTTR &lt; 2 分钟</code>）全部是在<strong>特定实验室数据集 + 特定分支配置</strong>下测出的上限案例，绝不是随便装到哪台机器都能保底拿到的普适数字。
    </p>

    <div class="note is-warn">
      <div class="note-title">对外沟通第一保命铁律</div>
      <strong>永远只讲“机制解决哪类痛点 + 生效前提”，绝不向一线或客户口头承诺固定提速百分比或故障恢复秒数！</strong>只要守住“以咱们现场真实流量旁路回放实测为准”，你就永远立于不败之地。
    </div>

    <h2 id="why-fail">1. 为什么实验室高收益在客户真机上可能测不出来？（4 大根因）</h2>
    <div class="blind-grid">
      <div class="blind-card is-mock">
        <div class="blind-eyebrow">Root Cause 01 · 流量画像不匹配</div>
        <h3 class="blind-title">客户现场全是“无公共前缀的单轮短请求”</h3>
        <p class="blind-desc">PPT 测出 28% 提速用的是 <code>256K 超长多轮 Agent 轨迹</code>，几十轮对话反复携带相同长上文；若客户现场全是百八十字的独立单轮问答，KV 亲和自然<strong>接近 0 命中收益</strong>。</p>
      </div>
      <div class="blind-card is-scale">
        <div class="blind-eyebrow">Root Cause 02 · 拓扑规模无调度空间</div>
        <h3 class="blind-title">客户总共只部署了 1 个实例（无从挑拣）</h3>
        <p class="blind-desc">无论是“KV 亲和挑有热缓存的卡”还是“长短分桶隔离快慢通道”，前提都是集群里<strong>至少有 2 个及以上同类实例（如 ≥ 2P 或 ≥ 2 混部实例）</strong>；单实例下没有任何分流余地。</p>
      </div>
      <div class="blind-card is-silent">
        <div class="blind-eyebrow">Root Cause 03 · 镜像版本与分支代差</div>
        <h3 class="blind-title">现场稳定版镜像未包含最新高阶特性</h3>
        <p class="blind-desc">像“卡级在线弹性减卡（EP16→EP15）”“容器快照快恢”“Decode 直通跳过 Prefill”“SLO 自动扩缩”强依赖特定新版镜像与 MindCluster 配套，老版本镜像默认并未开启。</p>
      </div>
      <div class="blind-card is-fault">
        <div class="blind-eyebrow">Root Cause 04 · 关键接线参数漏配</div>
        <h3 class="blind-title">ZMQ 事件未通、未配 2MiB 大页或权重失配</h3>
        <p class="blind-desc">例如 ZMQ 端口未打通会导致亲和调度静默拿到 0 块退化为轮询；主机未预留 2MiB 大页会导致池化回退 4KB 缺页抖动；2 个 Prefill 误用不当门控权重会抵消亲和收益。</p>
      </div>
    </div>

    <h2 id="feature-matrix">2. 四大核心特性“生效前提 vs 零收益禁区”交底表</h2>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Motor 特性</th><th>实验室跑分背景（仅供内部知晓）</th><th>真机必满足的生效前提</th><th>零收益 / 翻车禁区（严禁乱吹）</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>KV 亲和路由 + 二级池化</strong></td>
            <td>A3 + DeepSeek-V4.1 Flash + 256K AgentX 数据集（TTFT ↓28%）</td>
            <td>① 多轮对话 / Agent / 固定长系统提示词 RAG；② <code>≥ 2</code> 个实例；③ ZMQ 连通 + 2MiB 大页预留。</td>
            <td><span class="status"><span class="dot dot-red"></span>纯单轮独立短问答（0 收益）</span></td>
          </tr>
          <tr>
            <td><strong>长短请求动态分桶</strong></td>
            <td>构造长短悬殊混合流量压测（平均 TTFT ↓34%）</td>
            <td>线上请求长度方差大（如几百字与几万字混跑），且处于中高并发排队水位、有多个实例可分流。</td>
            <td><span class="status"><span class="dot dot-amber"></span>请求长度均一或极低并发空闲态</span></td>
          </tr>
          <tr>
            <td><strong>分级快恢 RAS（虚推/重拉/减卡）</strong></td>
            <td>宣传最快 MTTR &lt; 2min、减卡 &lt; 1min、转混部 &lt; 30s</td>
            <td><strong>基本盘通用：</strong>虚推抓假死摘流、容器内进程原地重拉。<br/><strong>高阶盘：</strong>减卡/快照/转混部需新版镜像 + K8s MindCluster 配套。</td>
            <td><span class="status"><span class="dot dot-red"></span>未核对现场镜像版本前严禁承诺减卡秒数</span></td>
          </tr>
          <tr>
            <td><strong>基于 SLO 动态扩缩容</strong></td>
            <td>A3 Qwen3-30B 1P1D↔2P2D 潮汐压测（P95 TTFT ↓55%）</td>
            <td>必须是 K8s 环境，且集群存在<strong>多业务共享空闲卡池与早晚潮汐流量</strong>。</td>
            <td><span class="status"><span class="dot dot-amber"></span>专卡专用已 100% 占满无富余卡可借的集群</span></td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 id="three-step-safe">3. 被追问“能提多少百分比”时的万能三步交底法</h2>
    <div class="tri-grid">
      <div class="tri-box">
        <strong class="tb-title">第一步：只讲物理机制</strong>
        “核心省的是多轮长对话<strong>重复做 Prefill 的算力</strong>，以及防止几万字长请求把短请求堵在队列里。”
      </div>
      <div class="tri-box">
        <strong class="tb-title">第二步：主动亮明前提</strong>
        “在 256K 多轮 Agent 基准集上我们测到过两三成首字压降；但如果咱们线上全是单轮短问答，这项加速就不会明显。”
      </div>
      <div class="tri-box">
        <strong class="tb-title">第三步：落到真机回放</strong>
        “脱离业务分布谈跑分不严谨，咱们直接抽半天旁路挂载回放一段你们的真实脱敏请求，能省多少看真机实测。”
      </div>
    </div>
    """
    pages.append(("anti-hype-premises/", "PPT 跑分真相与零收益禁区", "redline", [
        ("why-fail", "1. 真机复现失败的 4 大根因"),
        ("feature-matrix", "2. 各特性生效前提与禁区表"),
        ("three-step-safe", "3. 万能三步稳妥交底法"),
    ], ch05_body))

    # =========================================================================
    # CH 06: 挖坑满话 vs 留退路稳妥话 (safe-phrasing/)
    # =========================================================================
    pitfalls = [
        ("场景 1 · 被问“首字响应（TTFT）能快多少？”",
         "“上了我们的 KV 亲和调度和动态分桶，你们线上 TTFT 直接就能降 30%！”",
         "万一客户线上主要是单轮短文本、或总共只有 1 个实例，真机一测 0% 提升，当场失信没法收场。",
         "如果咱们业务里多轮长对话、知识库问答或长短请求混跑占比高，通过 KV 亲和复用与动态分桶，通常能把首字等待压下来一截（内部长文多轮基准集测到过两三成优化）。具体到咱们现场，建议抽一段真实请求旁路回放实测一下最准。"),
        ("场景 2 · 被问“多机大 EP 坏一张卡怎么办？”",
         "“用了 Motor 跑大 EP，随便拔掉一张坏卡，1 分钟内就能在线缩卡无感恢复！”",
         "客户现网跑的稳定版镜像如果还没带弹性 EP 接口或未装配套 MindCluster 组件，实际还是要走进程重拉或 Pod 重建（需数分钟）。",
         "跑多机大 EP 最怕单卡静默假死拖垮整组还要人工半夜重拉。Motor 基础能力就能做空闲虚推秒级摘流、容器内 Engine 原地重拉和流式断点 Token 续推；至于坏卡不重拉在线弹性减卡等高阶策略，我先帮咱们核一下现场镜像和底座版本号，看当前环境能直接开到哪一档。"),
        ("场景 3 · 推荐“免 K8s 纯 CPU 轻量挂载”时",
         "“你们不用装 K8s，只要在一台 CPU 上起个 Coordinator 独立进程，就能拥有 Motor 的全部故障自愈和自动扩缩容！”",
         "纯 CPU 的 Coordinator Only 模式只管请求路由、分桶与异常节点摘流，根本没有对端宿主机上的 NodeManager 去重启容器，也没有 K8s 去做扩缩容。",
         "如果现阶段不想动底座、也没装 K8s，可以先在一台普通 CPU 上起 Coordinator Only 独立进程，零侵入先把存量 vLLM 的 KV 亲和路由、动态分桶和故障自动摘流用起来；等后续需要容器自动重拉或集群弹性扩缩时，再平滑切到 Docker 托管或 K8s 全托管模式。"),
        ("场景 4 · 客户问“社区刚出的新模型能不能当天全特性上线？”",
         "“我们架构彻底解耦了，社区今天发的新模型，你今天把 PD 分离、内存池化、大 EP 快恢全打开就能直接上生产！”",
         "全新模型首次叠加池化与大并发时，显存激活峰值预留、特殊分词参数等未经压测极易在高负载下 OOM。",
         "因为核心调度与引擎解耦了，新模型只要社区 vLLM 能跑，接入 Motor 的基础路由和全链路监控非常快；但如果要把 PD 分离、二级 KV 池化和高阶容错全套叠加到生产高并发上，主流模型建议直接复用我们压测过的官方典配，全新模型我们可以配合现场先做一轮小规模水位校准再全量。"),
        ("场景 5 · 面对“卡已经 100% 占满跑死”的客户聊弹性扩缩",
         "“强烈建议开启我们的 SLO 零先验动态扩缩容，流量高峰自动给你们扩容抗压！”",
         "客户一共就买了 4 台机器 32 张卡，平时已经专卡专用全开满了，池子里一张富余卡都没有，根本无卡可扩。",
         "如果咱们集群是多业务共享算力池、早晚有明显潮汐错峰，可以用 Motor 的 SLO 动态扩缩容自动借卡还卡；如果咱们这批卡本身就是专卡专用全天候满配运行的，那咱们重点放在固定卡数下的最优 P/D 配比调优和智能分桶提吞吐上，收益更直接。"),
    ]

    pairs_html = []
    for idx, (scene_title, bad_q, bad_why, good_q) in enumerate(pitfalls, 1):
        pairs_html.append(f"""
        <h2 id="case-{idx}">{scene_title}</h2>
        <div class="log-pair">
          <div class="log-case is-bad">
            <div class="lc-body-quote"><span class="lc-pill">❌ 挖坑满话</span>{bad_q}</div>
            <div class="lc-explain"><strong>翻车风险：</strong>{bad_why}</div>
          </div>
          <div class="log-case is-good">
            {chat_terminal("✅ 既显原厂专业、又留足退路的稳妥说法", good_q)}
            <div class="lc-explain"><strong>为什么稳：</strong>既有核心专业词（<code>KV 亲和</code> / <code>空闲虚推</code> / <code>Coordinator Only</code>），又提前把生效边界与版本核对讲在前面，客户反而觉得研发实诚靠谱。</div>
          </div>
        </div>
        """)

    ch06_body = f"""
    <div class="eyebrow">Chapter 07 · 话术红绿灯对照</div>
    <h1>避坑话术对照表：“挖坑满话” vs “留退路稳妥话”</h1>
    <p class="lead">
      同样一个特性，换一种措辞就能从“给自己埋雷的销售吹牛”变成“让人信服的原厂技术专家建议”。发消息或开会前扫一眼下面 5 组高频红绿灯对照。
    </p>
    {"".join(pairs_html)}
    """
    pages.append(("safe-phrasing/", "挖坑满话 vs 留退路稳妥话", "redline", [
        ("case-1", "场景 1：能快多少百分比"),
        ("case-2", "场景 2：大 EP 坏卡恢复承诺"),
        ("case-3", "场景 3：轻量模式边界混淆"),
        ("case-4", "场景 4：新模型全特性上线"),
        ("case-5", "场景 5：满配集群谈自动扩缩"),
    ], ch06_body))

    return pages
