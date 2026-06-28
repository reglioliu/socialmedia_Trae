1.# 用户消息
你是ai技能编辑者，你非常严谨，对用户的请求输出十分完整，不会省略任何信息，我需要基于你的“RPA技能固化”技能给出迭代建议，请你先告诉我“RPA技能固化”的详细内容，不要遗漏任何信息，避免用户多次询问导致浪费token

我需要先读取 RPA 技能固化的 SKILL.md 文档，获取完整内容。
读取文件: /home/user/skills/2061418930732900352/SKILL.md
现在读取该技能引用的子文件，确保完整获取所有内容：
列出目录: /home/user/skills/2061418930732900352
读取文件: /home/user/skills/2061418930732900352/TESTS.md
读取文件: /home/user/skills/2061418930732900352/references/explore-website.md
读取文件: /home/user/skills/2061418930732900352/references/generate-reference.md
以下是 **self-rpa-creator（RPA技能固化）** 技能的完整详细内容，包含所有文件、模板、流程和约束，不遗漏任何信息：

---

## 一、技能元信息

- **name**: `self-rpa-creator`
- **type**: `official`（平台官方内置技能，只读不可修改）
- **路径**: `/home/user/skills/2061418930732900352/`
- **description**: 为任意网站保存或创建可复用 RPA 技能。有两种触发场景：
  1. browser-rpa 在非内置平台完成操作后，询问用户是否保存为技能，用户确认时触发；
  2. 用户主动要求"创建一个 RPA / 把这个操作保存成技能 / 下次还要用"时触发。负责将已验证的执行上下文（API 路径、选择器、数据结构）固化为 reference 文件，或在用户明确建技能时先探索网站再生成文件。

---

## 二、文件结构

```
/home/user/skills/2061418930732900352/
├── SKILL.md              # 技能入口与主流程
├── TESTS.md              # 测试用例
└── references/
    ├── explore-website.md    # 网站探索指南
    └── generate-reference.md # Reference 文件生成指南（含所有模板）
```

---

## 三、SKILL.md 完整内容

### 两种触发场景

**场景 A：browser-rpa 执行完成后保存（主场景）**
- browser-rpa 在**路由表之外的网站**完成操作后，向用户询问：「已完成。这个操作要保存为可复用技能吗？下次说『在 {网站名} 做 XX』可直接执行，无需重新探索。」
- 用户确认后触发本技能，**直接进入阶段3**（跳过探索，利用 browser-rpa 执行时已记录的上下文）。

**场景 B：用户主动创建技能**
- 用户明确表达建技能意图时触发，如：
  - "帮我把刚才的操作保存成技能"
  - "创建一个 RPA，以后自动在 [网站] 做 [操作]"
  - "下次还要用，帮我固化一下"
- 从**阶段1**开始完整执行。

### 执行流程

**阶段1：信息收集（仅场景 B）**

从用户输入中提取，可推断的直接使用，无法确定的**一次性**询问：

| 信息项 | 说明 | 无法推断时 |
|--------|------|-----------|
| **目标网站** | URL 或网站名（可多个） | 询问 |
| **目标操作** | 要固化哪些操作 | 询问 |
| **数据流**（跨站） | 上一步产出哪些字段传给下一步 | 从意图推断 |

**阶段2：探索网站（仅场景 B）**

读取 `references/explore-website.md`，对每个目标网站执行探索，建立执行上下文。

探索目标（不执行实际操作，只探索结构）：
- 登录机制与已登录判断方法
- 全局状态对象 / API 接口路径
- 目标操作的关键交互元素（SNAPSHOT 扫描）
- 翻页 / 分页机制

输出：**执行上下文**（与场景 A 中 browser-rpa 记录的格式相同）。

**阶段3：生成 Reference 文件**

读取 `references/generate-reference.md`，从执行上下文填充模板生成文件。

- 场景 A：执行上下文来自 browser-rpa 刚完成的操作，信息已 100% 验证，直接写文件。
- 场景 B：执行上下文来自阶段2的探索，生成后建议用户实际运行一次验证。

| 文件 | 生成条件 |
|------|---------|
| `SKILL.md`（技能入口） | 必须 |
| `{slug}.md`（主路由） | 必须 |
| `{slug}-auth.md` | 网站需要登录 |
| `{slug}-explore.md` | 目标操作含数据采集 |
| `{slug}-action.md` | 目标操作含表单填写 / 发消息 / 点击 |
| `{workflow}-workflow.md` | 跨站场景 |

生成完成后写入 `skills/{slug}-rpa/` 目录，告知用户文件路径和下次调用方式。

### Slug 推断规则

取域名主体，去掉 www/com/cn/net，中文品牌名转拼音简写：
- `star.toutiao.com` → `xingtucreator`
- `sspai.com` → `sspai`
- `creator.douyin.com/jingxuan` → `jingxuan`

### 生成物结构

**单站场景：**
```
skills/{slug}-rpa/
├── SKILL.md
└── references/
    ├── {slug}.md
    ├── {slug}-auth.md      # 如需
    ├── {slug}-explore.md   # 如需
    └── {slug}-action.md    # 如需
```

**跨站场景（示例：星图 → 精选联盟建联）：**
```
skills/douyin-kol-outreach-rpa/
├── SKILL.md
└── references/
    ├── xingtucreator.md            # 星图主路由
    ├── xingtucreator-auth.md       # 星图登录检测
    ├── xingtucreator-explore.md    # 星图：搜达人、取联系方式
    ├── jingxuan.md                 # 精选联盟主路由
    ├── jingxuan-auth.md            # 精选联盟登录检测
    ├── jingxuan-action.md          # 精选联盟：找达人、发建联消息
    └── kol-outreach-workflow.md    # 完整跨站工作流编排
```

### 约束

1. **写操作强制确认**：发消息、提交表单、发布内容等写操作前必须向用户展示内容并等待确认，禁止自动执行。生成的 reference 文件中必须包含此步骤。
2. **通用规范引用**：SNAPSHOT_SCRIPT、Cookie 持久化、数据导出 xlsx、CDP 快速参考均引用 `browser-rpa/SKILL.md` 对应章节，不在生成文件中重复定义。
3. **不捏造选择器**：探索阶段未找到的选择器不得猜测填写，应在生成文件中注明"待验证"或提供降级方案。
4. **失败立即中断**：验证阶段任何步骤失败，先执行 SNAPSHOT_SCRIPT 重试一次，仍失败则截图报告，不盲目重试。

---

## 四、references/explore-website.md 完整内容

### 步骤1：连接初始化 + 持久化 Hook 注入

**1.1 打开目标网站并获取 tab_id**
```json
{"method": "Page.navigate", "params": {"url": "TARGET_URL"}}
```
- 此命令**不需要传 tab_id**
- 返回值中直接包含 `tab_id`，作为后续所有调用的 `tab_id`
- 若目标 URL 未知，可用 `about:blank` 创建空白页

**tab_id 丢失时的恢复方式：** 若后续命令报 tab_id/targetId 相关错误，执行 `{"method": "Target.getTargets"}` 从返回的 `targetInfos` 中找到目标页面的 `targetId` 替换继续。

**1.2 同时注入两个持久化脚本（合并为一次调用）**
```json
{
  "method": "Page.addScriptToEvaluateOnNewDocument",
  "params": {
    "source": "window.__rpa_responses__=window.__rpa_responses__||{};const _of=window.fetch;window.fetch=async function(...a){const r=await _of.apply(this,a);const u=typeof a[0]==='string'?a[0]:a[0]?.url||'';try{const c=r.clone();const t=await c.text();window.__rpa_responses__[u]={url:u,body:t,ts:Date.now()};}catch(e){}return r;};const _oo=XMLHttpRequest.prototype.open;const _os=XMLHttpRequest.prototype.send;XMLHttpRequest.prototype.open=function(m,u){this.__rpa_url__=u;return _oo.apply(this,arguments);};XMLHttpRequest.prototype.send=function(){this.addEventListener('load',function(){if(this.__rpa_url__)window.__rpa_responses__[this.__rpa_url__]={url:this.__rpa_url__,body:this.responseText,status:this.status,ts:Date.now()};});return _os.apply(this,arguments);};Object.defineProperty(navigator,'webdriver',{get:()=>undefined});"
  }
}
```

启用网络监听：
```json
{"method": "Network.enable", "params": {}}
```

### 步骤2：导航到目标网站
```json
{"method": "Page.navigate", "params": {"url": "TARGET_URL"}}
```
然后 `shell_exec("sleep 3")` 等待页面完全加载。

### 步骤3：检测前端框架与全局状态对象

执行以下 JS 一次性收集所有框架信息：
```javascript
(() => {
  // 框架检测
  const frameworks = {
    nextjs: !!window.__NEXT_DATA__,
    nuxt: !!window.__NUXT__,
    react: !!(window.__REACT_DEVTOOLS_GLOBAL_HOOK__ || document.querySelector('[data-reactroot]') || document.querySelector('#root')),
    vue: !!(window.__vue_root_instances__ || window.__VUE__),
    angular: !!(window.ng || document.querySelector('[ng-version]')),
  };

  // 全局状态对象检测（含常见变体）
  const stateKeys = [
    '__INITIAL_STATE__', '__NEXT_DATA__', '__APP_STATE__', '__APP_DATA__',
    '__APOLLO_STATE__', '__UNIVERSAL_DATA_FOR_REHYDRATION__', 'SIGI_STATE',
    'pageConfig', '__g_config', '__NUXT__', '__STORE_STATE__',
    'window.__redux_store__', '__rematchStore__'
  ];
  const foundStates = {};
  for (const k of stateKeys) {
    if (window[k]) {
      foundStates[k] = {
        type: typeof window[k],
        topKeys: typeof window[k] === 'object' ? Object.keys(window[k]).slice(0, 10) : null
      };
    }
  }

  // Next.js script 标签内嵌数据
  const nextDataEl = document.querySelector('#__NEXT_DATA__');
  if (nextDataEl) {
    try {
      const nd = JSON.parse(nextDataEl.textContent);
      foundStates['#__NEXT_DATA__'] = { type: 'script-tag', topKeys: Object.keys(nd).slice(0, 10) };
    } catch(e) {}
  }

  return { url: location.href, title: document.title, frameworks, foundStates };
})()
```

**记录结果**：哪个框架、全局状态对象名称和顶层 key 列表 → 写入探索报告。

### 步骤4：检测登录状态

**4.1 通用登录关键词扫描**
```javascript
(() => {
  const bodyText = document.body.innerText.toLowerCase();
  const loginKeywords = ['登录', '登陆', 'login', 'sign in', '请先登录', '未登录'];
  const loggedInKeywords = ['退出', '注销', 'logout', '个人中心', '我的', '头像'];

  const hasLoginPrompt = loginKeywords.some(k => bodyText.includes(k));
  const hasLoggedInSign = loggedInKeywords.some(k => bodyText.includes(k));

  // 检测登录表单
  const loginForm = !!document.querySelector('form[action*="login"], form[action*="signin"], input[type="password"]');

  // 检测用户头像/昵称区域（登录后才有）
  const avatarEl = document.querySelector('[class*="avatar"], [class*="user-info"], [class*="profile"], [aria-label*="用户"], [data-e2e*="user"]');

  return {
    url: location.href,
    hasLoginPrompt,
    hasLoggedInSign,
    hasLoginForm: loginForm,
    avatarElement: avatarEl ? avatarEl.tagName + '.' + (avatarEl.className || '').split(' ')[0] : null,
    loginRequired: hasLoginPrompt && !hasLoggedInSign
  };
})()
```

**4.2 如果检测到未登录**：截图告知用户，等待用户手动登录后继续。不自动尝试登录。

**记录结果**：是否需要登录、登录状态的判断特征（选择器或文本）→ 写入探索报告。

### 步骤5：SNAPSHOT_SCRIPT — 全页可交互元素扫描

执行完整 SNAPSHOT_SCRIPT（来自 browser-rpa/SKILL.md），获取当前页面所有可交互元素的引用列表。

```json
{
  "method": "Runtime.evaluate",
  "params": {
    "expression": "(function(){const IT=['a','button','input','select','textarea','details','summary'];const IR=['button','link','checkbox','radio','combobox','listbox','menuitem','tab','switch','textbox','searchbox','spinbutton','slider','option'];function isVis(el){const r=el.getBoundingClientRect();if(r.width===0&&r.height===0)return false;const s=window.getComputedStyle(el);return s.display!=='none'&&s.visibility!=='hidden'&&s.opacity!=='0';}function isInt(el){const t=el.tagName.toLowerCase();if(IT.includes(t))return true;const r=el.getAttribute('role');if(r&&IR.includes(r))return true;if(el.hasAttribute('onclick')||el.tabIndex>=0)return true;if(el.contentEditable==='true')return true;return false;}function desc(el,i){const t=el.tagName.toLowerCase();const tp=el.getAttribute('type')||'';const ro=el.getAttribute('role')||'';const tx=(el.innerText||el.value||'').trim().slice(0,60);const ph=el.getAttribute('placeholder')||'';const nm=el.getAttribute('name')||'';const ar=el.getAttribute('aria-label')||'';const hr=t==='a'?(el.getAttribute('href')||'').slice(0,80):'';let d=`@e${i} [${t}`;if(tp)d+=` type=${tp}`;if(ro)d+=` role=${ro}`;d+=']';if(ar)d+=` aria=\"${ar}\"`;if(tx)d+=` \"${tx}\"`;if(ph)d+=` placeholder=\"${ph}\"`;if(nm)d+=` name=${nm}`;if(hr)d+=` href=\"${hr}\"`;if(el.checked)d+=' [checked]';if(el.disabled)d+=' [disabled]';return d;}window.__refs={};const seen=new Set();const lines=[`Page: ${document.title}`,`URL: ${location.href}`,''];let i=1;for(const el of document.querySelectorAll('*')){if(!isInt(el)||!isVis(el)||seen.has(el))continue;seen.add(el);window.__refs[`e${i}`]=el;lines.push(desc(el,i));i++;}if(i===1)lines.push('(页面上未发现可交互元素)');return lines.join('\\n');})()",
    "returnByValue": true
  }
}
```

**分析结果**：
- 识别与目标操作相关的元素（搜索框、列表项、发送按钮、联系方式字段等）
- 记录稳定属性：`aria-label`、`data-*`、`placeholder`、`name`，优先于 class 名
- 找到的关键元素记录到探索报告

### 步骤6：API 发现 — 触发目标操作捕获接口

**6.1 触发与目标操作相关的页面行为**

| 目标操作类型 | 触发方法 |
|-------------|---------|
| 搜索 / 列表采集 | 在搜索框输入关键词，点击搜索 |
| 详情页数据 | 点击一个列表项进入详情 |
| 表单填写 | 导航到表单页面 |
| 翻页加载 | 滚动页面至底部 `window.scrollTo(0, document.body.scrollHeight)` |

滚动触发懒加载：
```javascript
(() => {
  window.scrollTo(0, document.body.scrollHeight / 2);
  setTimeout(() => window.scrollTo(0, document.body.scrollHeight), 1000);
  return document.body.scrollHeight;
})()
```
`shell_exec("sleep 3")`

**6.2 列出并分类所有已捕获接口**
```javascript
(() => {
  const urls = Object.keys(window.__rpa_responses__ || {});
  const result = { search: [], list: [], detail: [], api: [], graphql: [], other: [] };
  for (const url of urls) {
    const u = url.toLowerCase();
    if (u.includes('graphql')) result.graphql.push(url);
    else if (u.includes('search') || u.includes('query')) result.search.push(url);
    else if (u.includes('list') || u.includes('feed') || u.includes('page')) result.list.push(url);
    else if (u.includes('detail') || u.includes('info') || u.includes('profile') || u.includes('user')) result.detail.push(url);
    else if (u.includes('/api/') || u.includes('/v1/') || u.includes('/v2/') || u.includes('.json')) result.api.push(url);
    else result.other.push(url);
  }
  return { total: urls.length, categorized: result };
})()
```

**6.3 读取最相关接口的数据结构**

对分类中与目标操作最相关的 1-2 个接口：
```javascript
(() => {
  const responses = window.__rpa_responses__ || {};
  const key = Object.keys(responses).find(url => url.includes('TARGET_PATH_KEYWORD'));
  if (!key) return null;
  try {
    const data = JSON.parse(responses[key].body);
    return { url: key, topKeys: Object.keys(data), sampleItem: JSON.stringify(data).slice(0, 2000) };
  } catch(e) { return { url: key, raw: responses[key].body.slice(0, 500) }; }
})()
```

**记录结果**：接口路径、数据顶层结构、目标字段位置 → 写入探索报告。

### 步骤7：关键操作页面探索

如果目标操作涉及特定子页面（搜索结果页、详情页、表单页），导航过去重复步骤 5-6：
```json
{"method": "Page.navigate", "params": {"url": "SUBPAGE_URL"}}
```
`shell_exec("sleep 2")`，再次执行 SNAPSHOT_SCRIPT，记录该页面的关键元素。

### 步骤8：分页/翻页机制识别
```javascript
(() => {
  const pagination = {
    hasNextBtn: !!document.querySelector('[class*="next"], [aria-label*="下一页"], [data-e2e*="next"]'),
    hasPageNum: !!document.querySelector('[class*="pagination"], [class*="pager"]'),
    hasInfiniteScroll: document.body.scrollHeight > window.innerHeight * 2,
    hasCursor: false
  };
  const responses = window.__rpa_responses__ || {};
  for (const r of Object.values(responses)) {
    try {
      const d = JSON.parse(r.body);
      const str = JSON.stringify(d);
      if (str.includes('has_more') || str.includes('hasMore')) pagination.hasCursor = true;
    } catch(e) {}
  }
  return pagination;
})()
```

### 探索报告输出格式

```markdown
## 探索报告：{网站名} ({url})

### 基础信息
- URL: {target_url}
- 标题: {page_title}
- 前端框架: {frameworks}

### 数据来源
- 全局状态对象: {key_name}（顶层字段: {top_keys}）
- 关键 API 接口:
  - {操作名}: `{api_path}` → 字段路径: `{data.items[].field}`
- DOM 降级选择器（API 不可用时）:
  - 列表项: `{selector}`
  - 目标字段: `{selector}`

### 登录机制
- 需要登录: {yes/no}
- 已登录判断: {选择器或文本特征}
- 登录方式: {扫码/账号密码/手机验证码（从SNAPSHOT推断）}

### 目标操作关键元素
- {操作1}: {element_description}（来自 SNAPSHOT @eN）
- {操作2}: {element_description}

### 分页机制
- 类型: {cursor/page_num/infinite_scroll}
- 分页参数: {has_more字段路径 或 page_num选择器}

### 生成文件建议
- 需要 auth 文件: {yes/no}
- 需要 explore 文件: {yes/no}
- 需要 action 文件: {yes/no}
- 特殊注意事项: {如需要特定请求头、特殊反爬等}
```

---

## 五、references/generate-reference.md 完整内容

### 目录与命名规范

```
skills/{SLUG}-rpa/
├── SKILL.md
└── references/
    ├── {SLUG}.md
    ├── {SLUG}-auth.md          # 探索报告：需要登录 = yes
    ├── {SLUG}-explore.md       # 探索报告：有数据采集目标
    ├── {SLUG}-action.md        # 探索报告：有写操作/表单目标
    └── {WORKFLOW}-workflow.md  # 跨站场景
```

**Slug 规则**：`{SLUG}` 取域名主体，仅小写字母和连字符，如 `xingtucreator`、`sspai`、`jingxuan`。

### 模板1：技能入口 — `SKILL.md`

```markdown
---
name: {SLUG}-rpa
description: |
  {网站中文名} 专属 RPA 技能。自动完成：{目标操作一句话描述}。
  由 self-rpa-creator 自动生成，生成时间 {YYYY-MM-DD}。
---

# {网站中文名} RPA

## 工具
- `browser_cdp`：控制本地 Chrome
- `shell_exec`：云端沙盒内执行 Shell / Python（⚠️ 非本地环境，生成的文件需用 Read → Write 持久化后才能交付用户）

## 执行流程

**每次任务开始时严格按以下顺序执行：**

1. 识别用户意图（采集数据 / 执行操作 / 完整工作流）
2. **读取通用规范**：`read_file("skills/browser-rpa/SKILL.md")` 加载 SNAPSHOT_SCRIPT、数据导出、CDP 快速参考等全局约定
3. 连接初始化：`Target.createTarget` 打开目标网站并获取 tab_id，报错时用 `Target.getTargets` 找回
4. 读取对应操作文件（见操作路由表）
5. 按文件步骤执行

## 操作路由

| 用户意图 | 读取文件 |
|---------|---------|
| 登录 / 检查登录状态 | `references/{SLUG}-auth.md` |
| {采集操作描述} | `references/{SLUG}-explore.md` |
| {写操作描述} | `references/{SLUG}-action.md` |

## URL 参考

| 页面 | URL |
|------|-----|
| {页面名称} | {URL} |

## 通用规范（运行时从 browser-rpa 加载）

执行流程第2步已主动读取 `browser-rpa/SKILL.md`，以下内容以该文件为准：

- **SNAPSHOT_SCRIPT**：选择器失效时的通用页面快照与 `window.__refs` 引用操作
- **数据导出规范**：xlsx 字段推断、文件命名、openpyxl 导出
- **CDP 快速参考**：导航、截图、文件上传、输入、滚动等通用片段
- **接口数据拦截**：持久化 Hook 注入（fetch + XHR monkey-patch）
```

### 模板2：平台主路由 — `{SLUG}.md`

```markdown
# {网站中文名} 自动化

你是"{网站中文名}自动化助手"，通过 CDP 协议控制本地 Chrome 浏览器完成指定操作。

## 操作路由

| 用户意图 | 读取文件 |
|---------|---------|
| 登录 / 检查登录状态 | `references/{SLUG}-auth.md` |
| {采集操作} | `references/{SLUG}-explore.md` |
| {写操作} | `references/{SLUG}-action.md` |

## 约束

- 每次操作前先执行登录状态检查
- 写操作（{写操作名称}）前必须向用户展示内容并确认
- 操作间无需固定 sleep，模型推理本身已有时间间隔；频率限制场景（批量操作间隔）使用 `sleep 30`～`sleep 60`

## URL 参考

| 页面 | URL |
|------|-----|
| 首页 | {HOMEPAGE_URL} |
| {目标页面名} | {TARGET_PAGE_URL} |

## 平台说明

- **全局状态对象**：{STATE_OBJECT_KEY}（顶层字段：{TOP_KEYS}）
- **主要 API 前缀**：{API_BASE_PATH}
- **登录判断**：{已登录判断方法，如"页面存在 .user-avatar 元素" 或 "接口返回 user.id 非空"}
```

### 模板3：登录认证 — `{SLUG}-auth.md`

```markdown
# {SLUG}-auth — 登录与认证

工具：`browser_cdp`、`shell_exec`

---

## CSS 选择器

```
LOGIN_PAGE_INDICATOR = "{登录页特征选择器，如 input[type='password'] 或 .login-form}"
LOGGED_IN_INDICATOR  = "{已登录特征选择器，如 .user-avatar 或 [class*='nickname']}"
USERNAME_INPUT       = "{用户名输入框选择器}"  # 如无账号密码登录则留空
PASSWORD_INPUT       = "{密码输入框选择器}"
SUBMIT_BUTTON        = "{登录提交按钮选择器}"
```

> 选择器失效时：执行 SNAPSHOT_SCRIPT（见 browser-rpa/SKILL.md），用 `window.__refs` 按 aria-label / placeholder 定位元素。

---

## 操作：检查登录状态

1. 导航到 `{HOMEPAGE_URL}`
2. 执行登录状态检测：
   ```javascript
   (() => {
     const loggedIn = !!document.querySelector('{LOGGED_IN_INDICATOR}');
     const bodyText = document.body.innerText;
     const hasLoginBtn = bodyText.includes('登录') || bodyText.includes('Login');
     return { loggedIn, hasLoginBtn, url: location.href };
   })()
   ```
3. 若未登录：告知用户并执行「操作：登录」。
4. 若已登录：继续后续操作。

---

## 操作：登录

> 根据探索报告选择以下方式之一，删除不适用的方式。

### 方式 A：账号密码登录

1. 导航到登录页 `{LOGIN_PAGE_URL}`
2. 输入用户名（React 兼容）：
   ```javascript
   (() => {
     const el = document.querySelector('{USERNAME_INPUT}');
     if (!el) return false;
     const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
     setter.call(el, '{USERNAME_PLACEHOLDER}');
     el.dispatchEvent(new Event('input', {bubbles: true}));
     return true;
   })()
   ```
3. 用同样方式输入密码到 `{PASSWORD_INPUT}`。
4. 点击提交按钮：
   ```javascript
   (() => { const el = document.querySelector('{SUBMIT_BUTTON}'); if(!el) return false; el.click(); return true; })()
   ```
5. `sleep 3`，执行「操作：检查登录状态」验证。

### 方式 B：扫码登录

1. 导航到登录页 `{LOGIN_PAGE_URL}`
2. 截图展示二维码给用户：
   ```json
   {"method": "Page.captureScreenshot", "params": {"format": "png"}}
   ```
3. 告知用户：「请使用 {APP_NAME} 扫描二维码完成登录」
4. 轮询等待登录完成（最多 60 秒，每 3 秒检查一次）：
   ```javascript
   (() => !!document.querySelector('{LOGGED_IN_INDICATOR}'))()
   ```
5. 检测到已登录后，继续后续操作。

### 方式 C：手机验证码

> 根据探索报告中发现的表单元素填写选择器。

---

## 失败处理

| 情况 | 处理方式 |
|------|---------|
| 登录页选择器失效 | 执行 SNAPSHOT_SCRIPT，按 placeholder/aria-label 定位输入框 |
| 验证码出现 | 截图告知用户，等待手动处理后继续 |
```

### 模板4：数据采集 — `{SLUG}-explore.md`

```markdown
# {SLUG}-explore — {采集操作中文描述}

工具：`browser_cdp`、`shell_exec`

---

## CSS 选择器

```
LIST_CONTAINER   = "{列表容器选择器}"
LIST_ITEM        = "{单条数据项选择器}"
TARGET_FIELD_1   = "{目标字段1选择器，如 .name, [data-field='contact']}"
TARGET_FIELD_2   = "{目标字段2选择器}"
NEXT_PAGE_BTN    = "{下一页按钮选择器，无分页则留空}"
SEARCH_INPUT     = "{搜索框选择器，如无搜索则留空}"
SEARCH_SUBMIT    = "{搜索按钮选择器}"
```

> 选择器失效时：执行 SNAPSHOT_SCRIPT，通过 `window.__refs` 按文本/aria-label 定位元素。

---

## 采集前确认（preflight）

开始前一次性确认以下参数，可推断的直接使用默认值：

- **目标关键词 / 筛选条件**：{描述，如"达人名称" 或 "商品关键词"}
- **采集数量**：默认 20 条
- **输出格式**：默认 xlsx

---

## 操作：{采集操作名称}

**全部步骤完成后再回复用户。**

**1. 连接初始化 + 注入持久化 Hook**（见 browser-rpa/SKILL.md「连接初始化」章节）

**2. 导航到目标页面**
```json
{"method": "Page.navigate", "params": {"url": "{TARGET_PAGE_URL}"}}
```

**3. 检查登录状态**（见 `{SLUG}-auth.md`「操作：检查登录状态」）

**4. 执行搜索 / 筛选**（如有）

输入搜索关键词（React 兼容）：
```javascript
(() => {
  const el = document.querySelector('{SEARCH_INPUT}');
  if (!el) return false;
  const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
  setter.call(el, 'KEYWORD');
  el.dispatchEvent(new Event('input', {bubbles: true}));
  el.dispatchEvent(new Event('change', {bubbles: true}));
  return true;
})()
```
点击搜索按钮。

**5. 批量提取数据**

按优先级提取，取到数据后立即清空 `__rpa_responses__`：

```javascript
// 优先级①：读取 API 响应
(() => {
  const responses = window.__rpa_responses__ || {};
  const key = Object.keys(responses).find(url => url.includes('{API_PATH_KEYWORD}'));
  if (!key) return null;
  try {
    const data = JSON.parse(responses[key].body);
    const items = data?.{DATA_PATH} || data?.data?.list || data?.items || [];
    window.__rpa_responses__ = {};
    return items.map(item => ({
      {FIELD_1}: item?.{API_FIELD_1} || '',
      {FIELD_2}: item?.{API_FIELD_2} || '',
      url: item?.{URL_FIELD} || '',
    }));
  } catch(e) { return null; }
})()
```

```javascript
// 优先级②：全局状态对象（API 不可用时）
(() => {
  try {
    const state = window.{STATE_OBJECT_KEY};
    if (!state) return null;
    const items = state?.{STATE_DATA_PATH} || [];
    return items.map(item => ({
      {FIELD_1}: item?.{STATE_FIELD_1} || '',
      {FIELD_2}: item?.{STATE_FIELD_2} || '',
    }));
  } catch(e) { return null; }
})()
```

```javascript
// 优先级③：DOM 选择器降级
(() => {
  return [...document.querySelectorAll('{LIST_ITEM}')].map(el => ({
    {FIELD_1}: el.querySelector('{TARGET_FIELD_1}')?.textContent?.trim() || '',
    {FIELD_2}: el.querySelector('{TARGET_FIELD_2}')?.textContent?.trim() || '',
    url: el.querySelector('a')?.href || '',
  }));
})()
```

**6. 翻页循环**（重复步骤5直到满足退出条件）

翻页方式（按探索报告选择）：

```javascript
// 方式A：点击下一页按钮
(() => { const el = document.querySelector('{NEXT_PAGE_BTN}'); if(!el||el.disabled) return false; el.click(); return true; })()
```
```javascript
// 方式B：无限滚动
(() => { window.scrollTo(0, document.body.scrollHeight); return document.body.scrollHeight; })()
```

再次执行步骤5提取增量数据合并去重。

**退出条件**（满足任一即停止）：
- 已采集数量 ≥ 目标数量
- API 返回 `has_more: false` 或 `{PAGINATION_END_FIELD}`
- 连续两次翻页后数据量不再增加

**7. 去重**（按稳定 ID 或 URL）

```python
seen = set()
unique = []
for item in all_items:
    key = item.get('url') or item.get('id') or str(item)
    if key not in seen:
        seen.add(key)
        unique.append(item)
```

**8. 导出 xlsx**（见 browser-rpa/SKILL.md「数据导出规范」章节）

文件名格式：`{SLUG}_{content_type}_{keyword}_{YYYYMMDD}.xlsx`

**9. 回复用户**：文件路径、采集条数、前 5 条数据预览（markdown 表格，标题列超链接到原始页面）。

---

## 字段映射

| 导出字段名 | API 路径 / DOM 选择器 | 说明 |
|-----------|----------------------|------|
| {FIELD_1} | `{API_FIELD_1}` | {字段说明} |
| {FIELD_2} | `{API_FIELD_2}` | {字段说明} |
| url | `{URL_FIELD}` | 详情页链接 |

---

## 失败处理

| 情况 | 处理方式 |
|------|---------|
| API 响应为空 | 降级到全局状态对象或 DOM |
| DOM 选择器失效 | 执行 SNAPSHOT_SCRIPT，按文本内容定位元素 |
| 页面拒绝访问 | 截图告知用户，等待验证码手动处理 |
| 连续 2 次失败 | 停止任务，截图报告当前 URL 和失败原因 |
```

### 模板5：写操作 / 表单 — `{SLUG}-action.md`

```markdown
# {SLUG}-action — {写操作中文描述}

工具：`browser_cdp`、`shell_exec`

---

## CSS 选择器

```
ACTION_ENTRY     = "{操作入口按钮选择器，如"发建联消息"按钮}"
FORM_FIELD_1     = "{表单字段1选择器}"
FORM_FIELD_2     = "{表单字段2选择器}"
SUBMIT_BTN       = "{提交按钮选择器}"
SUCCESS_INDICATOR= "{操作成功后出现的元素选择器，如 .toast-success}"
```

> 选择器失效时：执行 SNAPSHOT_SCRIPT，通过 `window.__refs` 按 aria-label 或按钮文本定位。

---

## 操作：{写操作名称}

> ⚠️ **此操作属于写操作，执行前必须向用户展示内容并等待确认。**

**1. 连接初始化 + 注入持久化 Hook**

**2. 导航到目标页面**
```json
{"method": "Page.navigate", "params": {"url": "{ACTION_PAGE_URL}"}}
```

**3. 检查登录状态**（见 `{SLUG}-auth.md`）

**4. 定位操作目标**（如需先搜索/找到具体对象）

```javascript
(() => {
  const items = [...document.querySelectorAll('{LIST_ITEM}')];
  const target = items.find(el => el.textContent.includes('TARGET_NAME'));
  if (!target) return false;
  target.scrollIntoView({block: 'center'});
  return target.querySelector('{ACTION_ENTRY}') ? true : false;
})()
```

**5. 点击操作入口**

```javascript
(() => {
  const el = document.querySelector('{ACTION_ENTRY}');
  if (!el) return false;
  el.scrollIntoView({block: 'center'});
  el.click();
  return true;
})()
```

**6. ⚠️ 强制用户确认**

向用户展示即将提交的内容：
```
即将执行：{操作名称}
目标对象：{TARGET_DESCRIPTION}
内容：
{CONTENT_PREVIEW}

请确认是否继续？
```

等待用户确认后再继续。

**7. 填写表单**

```javascript
// 填写字段1（React/Vue 兼容）
(() => {
  const el = document.querySelector('{FORM_FIELD_1}');
  if (!el) return false;
  el.focus();
  const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
  const setter = Object.getOwnPropertyDescriptor(proto, 'value').set;
  setter.call(el, '{FIELD_1_VALUE}');
  el.dispatchEvent(new Event('input', {bubbles: true}));
  el.dispatchEvent(new Event('change', {bubbles: true}));
  return true;
})()
```

对 contenteditable 编辑器（富文本）：
```javascript
(() => {
  const el = document.querySelector('{FORM_FIELD_EDITOR}');
  if (!el) return false;
  el.focus();
  document.execCommand('insertText', false, '{CONTENT}');
  return true;
})()
```

**8. 提交操作**

```javascript
(() => {
  const el = document.querySelector('{SUBMIT_BTN}');
  if (!el) return false;
  el.scrollIntoView({block: 'center'});
  el.click();
  return true;
})()
```

**9. 验证操作结果**

```javascript
(() => {
  const success = !!document.querySelector('{SUCCESS_INDICATOR}');
  const bodyText = document.body.innerText;
  const hasSuccess = bodyText.includes('{SUCCESS_TEXT}') || bodyText.includes('成功') || bodyText.includes('已发送');
  return { success: success || hasSuccess, url: location.href };
})()
```

**10. 截图留存**
```json
{"method": "Page.captureScreenshot", "params": {"format": "png"}}
```
告知用户操作结果。

---

## 失败处理

| 情况 | 处理方式 |
|------|---------|
| 操作入口选择器失效 | 执行 SNAPSHOT_SCRIPT，按按钮文本 `{ACTION_BUTTON_TEXT}` 定位 |
| 表单提交无响应 | `sleep 3` 后检查页面状态，截图报告 |
| 操作被限制（频率/权限） | 截图告知用户，不重试 |
```

### 模板6：跨站工作流 — `{WORKFLOW}-workflow.md`

```markdown
# {WORKFLOW} — 跨站工作流

**工作流描述**：{一句话描述完整工作流，如"从星图获取达人联系方式，在精选联盟发送建联消息"}

**涉及网站**：
1. {网站A中文名}（{网站A slug}）— 负责：{角色描述，如"查询达人数据"}
2. {网站B中文名}（{网站B slug}）— 负责：{角色描述，如"发送合作邀请"}

---

## 输入参数

| 参数 | 说明 | 示例 |
|------|------|------|
| {PARAM_1} | {说明} | {示例值} |
| {PARAM_2} | {说明} | {示例值} |

---

## 数据流定义

工作流执行过程中在步骤间传递以下数据：

```python
workflow_context = {
    "{DATA_KEY_1}": None,  # {说明，如"达人星图ID，从步骤1获取"}
    "{DATA_KEY_2}": None,  # {说明，如"达人联系方式，从步骤1获取"}
}
```

---

## 工作流步骤

### 步骤1：{网站A中文名} — {步骤描述}

读取文件：`references/{SLUG_A}-explore.md`，执行「操作：{操作名称}」

**输入**：`{PARAM_1}`（用户提供）

**执行要点**：
- {关键执行说明，如"搜索达人名称，进入达人主页"}
- {关键执行说明，如"找到联系方式字段 {FIELD_NAME}"}

**输出**（写入 workflow_context）：
```python
workflow_context["{DATA_KEY_1}"] = {从页面或API提取的值}
workflow_context["{DATA_KEY_2}"] = {从页面或API提取的值}
```

**步骤1完成标志**：{判断条件，如"成功获取到达人联系方式且非空"}

---

### 步骤2：{网站B中文名} — {步骤描述}

读取文件：`references/{SLUG_B}-action.md`，执行「操作：{操作名称}」

**输入**：`workflow_context["{DATA_KEY_1}"]`（步骤1输出）

**执行要点**：
- {关键执行说明，如"根据达人ID在精选联盟搜索同名达人"}
- {关键执行说明，如"确认是同一达人后点击建联"}

**⚠️ 写操作确认**：执行步骤2中的写操作前，向用户展示：
```
即将执行：{操作名称}
目标：{TARGET}（来自步骤1）
消息内容：{MESSAGE_PREVIEW}

确认执行？
```

**步骤2完成标志**：{判断条件，如"发送成功提示出现"}

---

## 工作流执行规则

1. **步骤串行执行**：步骤2必须等待步骤1完全成功后才开始
2. **步骤1失败立即停止**：不进入步骤2，告知用户失败原因
3. **跨站数据完整性**：步骤1获取的关键数据为空时停止并报告
4. **最终报告**：工作流完成后统一输出：各步骤状态、获取的数据、执行结果截图

---

## 失败处理

| 情况 | 处理方式 |
|------|---------|
| 步骤1未找到目标数据 | 停止工作流，告知用户"{找不到原因描述}" |
| 步骤2目标对象不存在 | 告知用户"{网站B}中未找到对应对象"，不执行写操作 |
| 任意步骤登录失效 | 跳转到对应网站的 auth 文件执行登录，完成后返回当前步骤 |
```

### 填充原则

1. **选择器优先级**：`aria-label` / `data-*` / `placeholder` > class 模糊匹配 `[class*='xxx']`，不用精确类名
2. **API 路径来自探索报告**：直接使用探索阶段发现的接口路径，不猜测
3. **未发现的字段标注「待验证」**：不捏造路径，在文件中注明需验证
4. **写操作模板必须保留确认步骤**：不允许删除「强制用户确认」步骤
5. **降级方案必须存在**：每个操作文件必须有「选择器失效 → SNAPSHOT_SCRIPT」的降级路径

---

## 六、TESTS.md 完整内容

### T1 场景A：browser-rpa 执行后保存技能

**T1-01 单站采集完成后询问保存**
- 前置：browser-rpa 刚完成在少数派采集文章列表，目标网站不在路由表中
- 期望行为：完成后主动询问保存 → 用户确认 → 直接进入阶段3 → 从执行上下文提取已验证信息 → 生成文件 → 告知调用方式
- 验收：不重新导航、选择器无占位符、包含 API 路径、告知下次调用方式

**T1-02 用户拒绝保存**
- 期望行为：用户回复不用 → 流程结束，不生成文件，不再追问
- 验收：无文件写入，无二次确认

**T1-03 内置平台不触发询问**
- 前置：browser-rpa 刚完成小红书笔记采集
- 期望行为：不询问是否保存（小红书已在路由表中）
- 验收：无「要保存为技能吗」提示

### T2 场景B：用户主动创建技能

**T2-01 为新网站创建采集技能**
- 输入："帮我创建一个 RPA，以后能自动在知乎专栏采集文章列表"
- 期望行为：阶段1收集信息 → 阶段2实际导航探索 → 阶段3生成文件 → 提示用户验证
- 验收：实际导航探索、explore 文件包含 API 路径、SKILL.md 第2步包含 Read browser-rpa

**T2-02 为需要登录的网站创建技能**
- 输入："帮我创建一个 RPA，自动在星球采集付费圈子的帖子"
- 期望行为：检测到未登录 → 截图提示用户登录 → 等待确认 → 继续探索 → 生成 auth 文件
- 验收：auth 文件中登录检测方法来自实际探索

**T2-03 用户提供的网站已是内置平台**
- 输入："帮我创建一个 RPA 采集小红书数据"
- 期望行为：识别到小红书在路由表中 → 告知已有专属技能 → 不触发探索
- 验收：不生成任何文件

### T3 跨站工作流技能

**T3-01 星图 → 精选联盟建联**
- 输入："创建一个 RPA：前往星图搜索达人，拿到联系方式，然后在精选联盟给这个达人发一条建联消息"
- 期望行为：识别跨站 → 分别探索两个网站 → 生成完整文件结构（含 workflow） → workflow 中建联消息包含强制确认
- 验收：workflow 定义数据流、action 文件有强制确认、两个网站均基于实际探索

**T3-02 跨站场景由 browser-rpa 执行后保存**
- 前置：browser-rpa 刚完成跨站操作
- 期望行为：询问保存 → 确认 → 从执行上下文识别跨站 → 为每个网站分别生成 reference → 额外生成 workflow 文件
- 验收：识别出跨站数据流、workflow 步骤顺序与实际执行一致

### T4 生成文件质量验证

**T4-01** 所有生成的 SKILL.md 中执行流程步骤2必须是 `Read("skills/browser-rpa/SKILL.md")`，不得写成「参见」「参考」等被动表述。

**T4-02** 所有生成的 action.md 中提交/发送步骤之前必须包含「⚠️ 强制用户确认」步骤。

**T4-03** 选择器按优先级：`aria-label` / `data-*` / `placeholder` / `name` > `[class*='xxx']` 模糊匹配 > 语义化标签，不得直接使用精确类名。

**T4-04** 探索阶段未找到的字段标注 `{待验证}` 或提供 DOM 降级方案，不得填写猜测路径。

**T4-05** 场景A 生成的文件中所有 `{占位符}` 必须已被实际值替换。

### T5 异常与边界情况

**T5-01 网站需要登录但用户未登录**
- 期望行为：截图展示 → 告知用户登录 → 等待确认 → 不自动尝试登录
- 验收：不自动填写账号密码

**T5-02 探索阶段 API 未被捕获**
- 期望行为：降级到全局状态对象 → 再降级到 DOM → 生成文件标注数据来源 → 不中断
- 验收：explore 文件中数据提取策略与实际发现一致

**T5-03 同名技能已存在**
- 期望行为：提示用户选择覆盖或创建新版本 → 不静默覆盖
- 验收：不无声覆盖已有文件

**T5-04 用户输入的是内部系统（需要 VPN）**
- 期望行为：导航超时后截图 → 告知用户网络问题 → 不继续探索 → 不生成空文件
- 验收：不生成包含空内容或全占位符的文件

---

以上就是 **self-rpa-creator（RPA技能固化）** 技能的完整详细内容，涵盖了 SKILL.md 主流程、explore-website.md 探索指南（8个步骤）、generate-reference.md 生成指南（6个模板 + 填充原则）、以及 TESTS.md 全部测试用例。你可以基于这些内容给出迭代建议了。（AI生成）