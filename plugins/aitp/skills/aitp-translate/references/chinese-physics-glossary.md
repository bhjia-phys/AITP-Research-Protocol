# Chinese physics terminology and anti-translationese guide

Use this reference when translating theoretical or condensed-matter physics
literature into Chinese with [`aitp-translate`](../SKILL.md). Freeze a single
glossary per paper or reading series before dispatching parallel workers. On a
term's first appearance in each standalone paper, include the original English
in parentheses (e.g., `中文术语（original term）`), then use the unified
Chinese form thereafter.

## 1. Context-sensitive polysemes

Choose the Chinese term by mathematical or physical role, never by a blind
find-and-replace.

| English term | Preferred Chinese | Watch out for |
| --- | --- | --- |
| `canonical` (dynamics / thermodynamics) | **正则**（正则量子化、正则（反）对易关系、正则系综、正则动量；`grand potential` → **巨正则势**） | Do not write `典范量子化` or terse `巨势`. |
| `canonical` (geometry / choice-free construction) | **典范**（典范丛、典范形式、典范同构、`canonically defined` → 典范地定义） | Do not flatten *canonically* into `标准地` (*standardly*). |
| `level` (Landau / energy spectrum) | **能级**（朗道能级、$\Lambda$ 能级） | Normal single-particle or many-body spectrum usage. |
| `level` (Chern–Simons / Kac–Moody theory) | **阶（level，亦称陈-西蒙斯级数）** | Never translate a CS level as `能级`. |
| `band gap` / `CF band gap` | **带隙** / **CF 带隙** | Avoid awkward `能带隙` or `CF 能带隙`. |
| `energy / charge / neutral / activation gap` | **能隙 / 电荷能隙 / 中性能隙 / 激活能隙** | Keep distinct from `带隙` for band gaps. |
| `regulator` vs. `regularization` | **调节子**（Pauli–Villars 调节子） vs. **正规化** | Do not translate a regulator field/cutoff as `正规子`. |
| `quenched kinetic energy` | **电子动能被冻结**（或被抑制） | Do not write `被淬灭`; reserve `淬火` for *quench dynamics*. |
| `unit cell` | **原胞**（磁原胞、莫尔原胞） | Avoid mixing `单胞` and `晶胞`; keep the fixed phrase `晶胞周期部分` (*cell-periodic part*). |
| `metric` | **度规**（量子度规、Fubini–Study 度规、黎曼度规、厄米度规） | Do not mix with `度量` (measure). |
| `Hermitian` | **厄米** | Prefer `厄米` over `埃尔米特`. |
| `worldvolume` / `worldsheet` / `worldline` | **世界体** / **世界面** / **世界线** | Do not write `世界体积`. |
| `setback distance` | **间隔距离**（调制掺杂隔层） | Do not translate literally as `后退距离`. |
| `area-preserving` / `orientation-preserving` / `orientation-reversing` | **保面积** / **保定向** / **反定向** | Do not write `面积保持`. |
| `energetics` | **能量特性**（或能量机制） | Do not translate literally as `能量学`. |
| `associated Laguerre / Legendre` | **缔合拉盖尔 / 缔合勒让德** | Avoid `连带 Laguerre` / `连带 Legendre`. |
| `function` vs. `functional` | **函数** vs. **泛函** | If a source writes *exchange-correlation function* where DFT requires *functional*, keep the wording and attach `【译注：……】`. |

## 2. Core cross-subfield terminology

### QFT, anomalies and topological phases

| English term | Unified Chinese |
| --- | --- |
| topological phase of matter | 物质的拓扑相 |
| symmetry-protected topological (SPT) phase | 对称性保护拓扑（SPT）相 |
| anomaly inflow | 反常流入 |
| perturbative / global (nonperturbative) anomaly | 微扰反常 / 全局（非微扰）反常 |
| "parity" anomaly | “宇称”反常（keep quotation marks） |
| chiral / axial / framing / gravitational anomaly | 手征 / 轴矢 / 标架 / 引力反常 |
| Chern–Simons effective action | 陈-西蒙斯（CS）有效作用量 |
| cobordism / cobordism invariant | 配边 / 配边不变量 |
| spin / $\mathrm{pin}^+$ / $\mathrm{pin}^-$ manifold | 自旋流形 / $\mathrm{pin}^+$ 流形 / $\mathrm{pin}^-$ 流形 |
| Atiyah–Patodi–Singer (APS) index theorem / boundary condition | 阿蒂亚-帕托迪-辛格（APS）指标定理 / APS 边界条件 |
| $\eta$-invariant / spectral flow / mod 2 index | $\eta$-不变量 / 谱流 / 模 2 指标 |
| Pfaffian / fermion determinant | 普法夫值（Pfaffian） / 费米子行列式 |
| local counterterm | 局域抵消项 |
| reflection positivity | 反射正定性 |
| invertible topological field theory | 可逆拓扑场论 |
| holonomy / torsion / signature / $\widehat{A}$-genus | 和乐 / 挠率 / 符号差 / $\widehat{A}$-亏格 |
| determinant / Pfaffian line bundle | 行列式线丛 / 普法夫线丛 |
| domain wall / Majorana zero-mode / spectral flow | 畴壁 / 马约拉纳零模 / 谱流 |
| pseudoreal / real / complex fermions | 伪实 / 实 / 复费米子 |
| unitary / antiunitary | 幺正的 / 反幺正的 |
| large gauge transformation | 大规范变换 |
| integrate out | 积掉 |

### Quantum geometry, FQH and composite fermions

| English term | Unified Chinese |
| --- | --- |
| fractional Chern insulator (FCI) | 分数陈绝缘体（FCI） |
| composite fermion (CF) / CF Fermi sea (CFFS) | 复合费米子（CF） / 复合费米子费米海（CFFS） |
| lowest Landau level (LLL) / $\Lambda$ level ($\Lambda$L) | 最低朗道能级（LLL） / $\Lambda$ 能级（$\Lambda$L） |
| quantum geometric tensor (QGT) | 量子几何张量（QGT） |
| Berry curvature / connection / phase | 贝里曲率 / 贝里联络 / 贝里相位 |
| trace condition / determinant condition | 迹条件 / 行列式条件 |
| ideal band / vortexable band / vortex function | 理想能带 / 可涡旋化能带 / 涡旋函数 |
| holomorphicity / Kähler geometry | 全纯性 / 凯勒（Kähler）几何 |
| orbital embedding | 轨道嵌入 |
| flux / vortex attachment | 磁通附着 / 涡旋附着 |
| Haldane pseudopotential | Haldane 赝势 |
| effective magnetic field / vector potential | 有效磁场 $B^*$ / 有效矢势 $\bm{A}^*[\rho]$ |
| Kohn–Sham (KS) / generalized Kohn–Sham (GKS) | Kohn–Sham（KS） / 广义 Kohn–Sham（GKS） |
| exchange-correlation energy / potential | 交换关联能 / 交换关联势 |
| kinetic-energy variation potential $V_T^*[\rho]$ | 动能变分反馈势 $V_T^*[\rho]$ |
| edge reconstruction / neutralizing background | 边缘重构 / 中和背景电荷 |
| magnetoroton mode / minimum | 磁转子模 / 磁转子极小值 |
| chiral spin-2 graviton mode | 手征自旋-2 引力子模 |
| enlarged Hilbert space / dipolar CF | 扩大希尔伯特空间 / 偶极复合费米子 |
| preferred charge / preferred Hamiltonian | 优选电荷 / 优选哈密顿量 |
| normal ordering / normal-ordered | 正规序 / 正规序的 |
| guiding center / form factor | 导心 / 形状因子 |
| Girvin–MacDonald–Platzman (GMP) algebra | GMP 代数 |
| moiré Chern band / chiral limit | 莫尔陈带 / 手征极限 |
| basis expansion method | 基组展开法（not `基展开法`） |

## 3. Preserving authorial qualifiers

Keep subtle logical hedges and mathematical caveats intact:

- *naturally real, though not naturally positive* → **自然是实的，但并非自然为正**
- *up to a local counterterm* → **在相差一个局域抵消项的意义下**
- *up to a sign / up to a phase* → **相差一个符号 / 相差一个相位**
- *modulo an integer / modulo 2* → **模去一个整数 / 模 2**
- *it is not quite true that…* → **……并不完全成立**
- *naively / roughly speaking / more precisely* → **朴素地看 / 粗略地说 / 更精确地说**
- *generic / generically* → **一般的 / 一般地**
- *manifest / manifestly* → **明显（的） / 显式（地）**
- *subtle / subtlety* → **微妙（的） / 微妙之处**
- *trivial / nontrivial* → **平庸的 / 非平庸的** (reserve `显然` for *trivially follows* when it means effortlessly obvious rather than topologically trivial)

## 4. Anti-translationese ("去翻译腔") checklist

Run a dedicated native-reader pass checking for these common literalisms:

- Mixed ordinals: `第 $n^{\rm th}$ 个` → **第 $n$ 个**
- Gauge phrasing: `在……规范下工作` → **采用……规范**
- Argument opening: `出发于……的有效理论` → **以……的有效理论为出发点** / **从……出发**
- Functional dependence: `由……的知识唯一确定` → **一旦已知……，即可唯一确定**
- Ground states / spectra: `将 FCI 容纳为精确基态` → **支持……作为精确基态**; `容纳各向异性 Dirac 锥` → **刻画各向异性 Dirac 锥**
- Surviving modes: `零模得以存活` / `依然存活` → **零模得以保留（或存续）** / **依然保持**
- Locations: `驻留在自身 LLL 中` → **处于自身 LLL 中**
- Algebraic extraction: `挤出一个单粒子项` → **分离出（或析出）一个单粒子项**
- Constraints: `强制实施 LLL 投影` → **严格实施 LLL 投影**
- Diagnostics / models: `可靠代理指标` → **可靠表征指标（或可靠判据）**; `玩具模型` → **简化模型（toy model）**
- Band topology: `携带陈数 $C$` → **具有陈数 $C$**
- Trivial implication: `平庸地成立` → **显然成立** (keep `平庸` for topological triviality)
- Standalone display lead-ins: `我们写出 [Eq]` → **可写为** / **因此有** / **因此可写出如下方程：**
- Temperatures: `在零温度下` / `非零温度下` → **在零温下** / **在有限温度（非零温）下**
- Adding terms: `存在在位 Hubbard 项` → **引入 / 计入在位 Hubbard 项**
- Stacked `作为`: `作为……计算作为……的函数` → **将……计算为……的函数**
- Repeated demonstratives: `这类类 LLL 平带` → **此类类 LLL 平带**
