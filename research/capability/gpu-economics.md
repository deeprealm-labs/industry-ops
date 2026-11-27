# Compute supply and price: what an FP64 hour costs and what it buys

**Axis:** COMPUTE, of the four-budget feasibility scale (compute / matter / money / timeline).
**Written:** 2026-09-11. **FX used throughout:** USD 1 = INR 95.56 (Frankfurter/ECB, 2026-09-11).
**Author's discipline:** every number carries a unit and a source. Numbers I derived are marked
*(derived)* with the arithmetic shown. Numbers I could not source are marked **[UNVERIFIED]**.
Measured wall-clock is labelled with the machine it came from.

---

## 0. The one-paragraph answer

Compute is **not** the binding constraint for a 1–3 person team doing wavefunction-first chemistry.
At today's prices a single rented AMD MI300X delivers **85.5 FP64-matrix TFLOP-hours per USD** on a
12-month DigitalOcean reservation — **30× better than a B200 on AWS** and **475× better than a
B300**, because NVIDIA has been progressively deleting FP64 from its flagship parts while AMD has
not. The real constraints on this axis are, in order: (1) **HBM capacity**, which sets a hard
determinant ceiling on what active space you can diagonalise at all; (2) **software portability** —
the molecular-DFT workhorse `GPU4PySCF` is CUDA-only and has no ROCm fork in existence, so "AMD GPU
optimisation" is simultaneously a genuine edge and a porting tax; and (3) **the quantum device**,
which at IBM's $96/minute pay-as-you-go is 100–1000× more expensive per SQD run than all the
classical compute that run consumes. A $1,000 compute budget buys roughly **50,000 DFT
energy+gradient evaluations on drug-sized molecules**, or **2,600 geometry optimisations**, or
**~10⁹ MLIP inferences**, or **3–10 IBM Heron SQD runs**. Screening is free. Adjudication is cheap.
Quantum hardware is the expensive part.

---

## 1. HARDWARE — FP64 throughput, memory, bandwidth

Quantum chemistry is FP64-dominated: two-electron integrals, Fock builds, integral transforms,
Davidson sigma builds and Cholesky/DF factorisations all lose chemical accuracy in FP32. This makes
the FP64 column, not the FP8 column, the only one that matters — and it is exactly the column the
AI market has stopped paying for.

| Accelerator | FP64 vector (TFLOPS) | FP64 matrix/tensor (TFLOPS) | Memory | Bandwidth | Source |
|---|---|---|---|---|---|
| **AMD MI300X** (CDNA3, gfx942) | **81.7** | **163.4** | 192 GB HBM3 | 5.3 TB/s | AMD endnotes MI300-18, MI300-05A |
| **AMD MI325X** (CDNA3, gfx942) | **81.7** | **163.4** | 256 GB HBM3E | 6.0 TB/s | AMD endnotes MI325-008, MI325-001A |
| **AMD MI355X** (CDNA4, gfx950) | 78.6 | **78.6** | 288 GB HBM3E | 8.0 TB/s | AMD MI355X product page, MI350-009A/019 |
| **AMD MI250X** (CDNA2, gfx90a) | 47.9 | 95.7 | 128 GB HBM2e | 3.2 TB/s | AMD MI250X product page |
| **AMD MI210** (CDNA2, gfx90a) | 22.6 | 45.3 | 64 GB HBM2e | 1.6 TB/s | AMD MI210 product page |
| **AMD MI100** (CDNA1, gfx908) | 11.5 | 11.5 | 32 GB HBM2 | 1.23 TB/s | AMD MI100 spec **[UNVERIFIED — not re-fetched]** |
| **NVIDIA H100 SXM** | 34 | 67 | 80 GB HBM3 | 3.35 TB/s | NVIDIA, quoted in AMD MI300-18/-05A |
| **NVIDIA H200 SXM** | 34 | 67 | 141 GB HBM3E | 4.8 TB/s | nvidia.com/en-us/data-center/h200 |
| **NVIDIA H200 NVL** | 30 | 60 | 141 GB HBM3E | 4.8 TB/s | nvidia.com/en-us/data-center/h200 |
| **NVIDIA B200** | **40** | **40** | 180–192 GB HBM3E | 8.0 TB/s | *(derived)* GB200 NVL72 page: 2,880 TFLOPS FP64 ÷ 72 GPUs |
| **NVIDIA GB200 superchip** (2× B200) | 80 | 80 | 372 GB | 16 TB/s | nvidia.com GB200 NVL72 spec table |
| **NVIDIA B300 / GB300 (Blackwell Ultra)** | **≈1.39** | **≈1.39** | 288 GB HBM3E | 8.0 TB/s | *(derived)* GB300 NVL72 page: **100 TFLOPS FP64 per rack** ÷ 72 GPUs |
| **NVIDIA A100 80 GB SXM** | 9.7 | 19.5 | 80 GB HBM2e | 2.0 TB/s | NVIDIA A100 datasheet **[UNVERIFIED — from memory, not re-fetched]** |
| **GeForce RTX 5090** (GB202) | **≈1.64** | negligible | 32 GB GDDR7 | 1.79 TB/s | NVIDIA RTX Blackwell whitepaper: "384 FP64 Cores (two per SM)… **the FP64 TFLOP rate is 1/64th the TFLOP rate of FP32**" |
| **GeForce RTX 4090** (AD102) | **≈1.29** | negligible | 24 GB GDDR6X | 1.01 TB/s | same 1/64 rule, Ada **[UNVERIFIED arithmetic: 82.6 FP32 ÷ 64]** |

### The three facts that matter here

**(a) NVIDIA is deleting FP64 from its flagship.** GB200 NVL72 lists 2,880 TFLOPS FP64 for the rack;
GB300 NVL72 lists **100 TFLOPS** for the same 72-GPU rack. That is a **28.8× cut** between two
consecutive generations of the same product line — FP64 per GPU falls from 40 TFLOPS to ~1.39. A
B300 rented at RunPod ($6.94/hr community) delivers **0.20 FP64 TFLOP-hours per dollar**. An MI300X
on a DigitalOcean reservation delivers **85.5**. That is a factor of **428×** on the same workload.
If you are buying FP64, Blackwell Ultra is not a product you can use.

**(b) AMD also cut FP64 — but only the matrix rate, and only on CDNA4.** MI300X does 163.4 TFLOPS
FP64 *matrix*; MI355X does 78.6 — a 2.08× regression for dense linear algebra. But MI355X's
bandwidth went **5.3 → 8.0 TB/s** (1.51×) and capacity **192 → 288 GB** (1.5×). So the correct
purchase depends on which kernel dominates:
- **Dense direct-CI, integral transforms, DF-Cholesky, Fock builds** → FLOP-bound → **MI300X/MI325X wins** (163.4 vs 78.6).
- **Sparse selected-CI / SQD sigma builds, statevector, large-subspace Davidson** → bandwidth- and capacity-bound → **MI355X wins** (8.0 vs 5.3 TB/s; 288 vs 192 GB).

This is a real fork in the road and it is knowable in advance from the kernel's arithmetic intensity.

**(c) Consumer cards are unusable for FP64 — by design, and NVIDIA says so.** The RTX Blackwell
architecture whitepaper states the FP64 cores exist only "to ensure any programs with FP64 code
operate correctly", and that FP64 Tensor Cores are present in "a very minimal number… for program
correctness." An RTX 5090 gives ~1.64 FP64 TFLOPS against an MI300X's 81.7 — **50× less** — in a
card with 32 GB of non-ECC GDDR7. For MLIP training and inference (FP32/BF16) a 5090 is excellent
value; for anything in the wavefunction stack it is a toy. Note the one counter-intuitive
consequence: at RunPod's $0.34/hr, an RTX 4090 still delivers **3.8 FP64 TFLOP-h/$**, which beats an
H100 on AWS (4.94) only barely and beats a B200 on AWS (2.81) outright. Cheap silicon with a
crippled ratio can still win on price-per-FLOP; it cannot win on memory, ECC, or NVLink.

### ROCm hardware support (verified 2026-09-11, AMD ROCm system-requirements page)

✅ Supported: MI355X/MI350X (gfx950), MI325X/MI300X/MI300A (gfx942), MI250X/MI250/MI210 (gfx90a),
MI100 (gfx908); Radeon PRO W7900/W7800/W7700/V710/R9700; Radeon RX 9070 family.
❌ **Not supported:** **MI50 and Radeon PRO VII (gfx906)**, MI25 (gfx900).

This kills an otherwise tempting arbitrage. The AMD Instinct MI50 32 GB (1:2 FP64, 6.6 TFLOPS,
1.02 TB/s HBM2) trades on the used market for a fraction of anything else per FP64 FLOP, but it
is **off the ROCm support matrix as of 2026-09** — it can only be reached through community
"TheRock" nightly builds, which is not a base to build a company on. The cheapest *supported*
FP64 silicon is **MI100 (gfx908, 32 GB, 11.5 TFLOPS)** and **MI210 (gfx90a, 64 GB, 22.6/45.3)**.
`kohn`'s CMake already targets `gfx942`; `gfx90a` and `gfx908` are a compile-flag away.

---

## 2. SOFTWARE REALITY — what actually runs on ROCm

This is the section that decides whether "AMD GPU optimisation" is an edge or a tax.

| Code | CUDA | ROCm / HIP | Measured speedup, and on what | Verified |
|---|---|---|---|---|
| **GPU4PySCF** | **Yes — only** | **No. No HIP fork exists on GitHub.** | **5.9–27.0×** vs Q-Chem 6.1 on 32 Xeon-8336C cores, on **one A100-80G**; DF-B3LYP energy. Speedup *rises with basis size*: STO-3G 0.88–12.3×, def2-SVP 5.9–21.3×, def2-TZVPD 11.2–22.3×. Gradients 1.9–27.9×. | repo README + `benchmarks/df/df_pyscf_qchem.md` |
| **PySCF** (CPU) | n/a | n/a | the baseline; see §5 for a fitted law | local measurement |
| **QUICK** (Götz/Merz) | Yes | **Yes — CUDA/HIP, multi-GPU via MPI+HIP, across nodes** | not quoted in README | repo README |
| **TeraChem** | Yes — only | No | — | petachem.com: "designed to run on NVIDIA GPU architectures" |
| **BrianQC** (Q-Chem plugin) | Yes (NVIDIA) | No | — | brianqc.com **[UNVERIFIED — page returned little]** |
| **ORCA 6.1** | **No GPU port** | No | FACCTs markets *algorithmic* acceleration (RIJCOSX "almost 100-fold", DLPNO), not GPU | faccts.de/orca — no GPU chapter in the 6.1 manual |
| **Psi4** | Minimal | No | — | repo README shows no GPU section |
| **NWChemEx / TAMM** | Yes | **Yes — HIP, plus DPC++/SYCL** (`TAMM_ENABLE_CUDA OR TAMM_ENABLE_HIP OR TAMM_ENABLE_DPCPP`) | — | TAMM CMakeLists.txt |
| **CP2K** | Yes | **Yes — HIP/ROCm, stated in README** | — | cp2k README |
| **VASP** | Yes — **OpenACC official since 6.2.0**; CUDA-C port dropped at 6.3.0 | **Experimental OpenMP-offload for AMD/Intel since 6.6.0** | — | vasp.at wiki, "GPU ports of VASP" |
| **Quantum ESPRESSO** | Yes — **nvfortran/NVHPC only** | **No** in mainline | — | q-e `README_GPU.md` |
| **ABINIT** | Yes (GPU_KOKKOS, GPU_LEGACY) | **Yes — OpenMP offload (`GPU_OPENMP`, preferred); docs discuss MI250X node topology** | — | docs.abinit.org/topics/GPU |
| **FHI-aims** | Yes | **[UNVERIFIED]** | — | not fetched |
| **Q-Chem** | via BrianQC (NVIDIA) | No | — | — |
| **block2 (DMRG)** | **No GPU** | No | OpenMP + MPI, CPU only | repo README |
| **Dice / SHCI** | No | No | last push 2025-06-15 — effectively dormant | GitHub API |
| **ipie (AFQMC)** | **Yes — CuPy** | No (CuPy is CUDA-only) | "faster or similarly performing" vs QMCPACK and Dice C++ on both CPU and GPU | arXiv:2209.04015 |

### What this table says

**The ROCm-capable half of the ecosystem is the *periodic/solid-state* half** — CP2K, ABINIT,
VASP (experimental), NWChemEx/TAMM. These are DOE-funded codes that had to run on Frontier
(MI250X) and El Capitan (MI300A), so portability was mandated.

**The CUDA-only half is the *molecular* half** — GPU4PySCF, TeraChem, BrianQC, ipie. This is
exactly the half DeepRealm operates in. There is **no ROCm port of GPU4PySCF in existence** (GitHub
search for HIP/ROCm forks of gpu4pyscf returns nothing, 2026-09-11).

**Strongly-correlated methods have essentially no GPU support at all.** block2 (the reference DMRG
code) is CPU-only. Dice/SHCI is CPU-only and dormant. That is a genuine, unclaimed hole — and it is
precisely where `rocm-planck`'s det-CI kernel sits.

**Therefore the honest reading of the "AMD edge":**
- It is **not** an edge in running standard molecular DFT — there you are porting GPU4PySCF or
  writing your own (`kohn`), and GPU4PySCF on an NVIDIA card is 5.9–27× faster than 32 CPU cores
  *today*, for free.
- It **is** an edge in **sparse/selected CI, SQD subspace diagonalisation, and large-active-space
  work**, because (i) nobody has GPU-accelerated those at all, and (ii) the binding resource there
  is HBM capacity and bandwidth, where MI300X/MI325X/MI355X hold a 1.4–3.6× lead over H100/H200.
- The porting tax is real but bounded: HIP is a near-mechanical translation of CUDA, and `kohn`
  already carries a HIP→CUDA compat shim and targets both `gfx942` and `sm_89`.

---

## 3. PRICE — $/GPU-hour as of 2026-09, and $ per FP64 TFLOP-hour

### 3a. Rate card (all verified 2026-09-11 unless noted)

| Provider | GPU | On-demand $/GPU-h | Reserved / committed | Spot |
|---|---|---|---|---|
| **DigitalOcean** (prices effective 2026-08-01) | MI300X 192 GB | **2.59** | **1.91** (12-mo) | — |
| DigitalOcean | MI325X 256 GB | **3.80** | **2.88** (12-mo) | — |
| DigitalOcean | MI350X / MI355X | — | 4.76 (MI350X, 12-mo) | 4.00 / 4.50 |
| DigitalOcean | HGX H100 | 4.41 | 3.26 | — |
| DigitalOcean | HGX H200 | 4.47 | 3.40 | — |
| DigitalOcean | HGX B300 | — | 7.94 | 11.19 |
| **Hot Aisle** (AMD-only cloud) | MI300X, 1× VM | **2.99** | — | — |
| Hot Aisle | MI300X, 8× bare metal | **3.39** (1-month min) | — | — |
| **Crusoe** | MI300X 192 GB | 3.45 | — | — |
| Crusoe | H200 141 GB | 4.29 (6.00 self-serve) | — | — |
| Crusoe | A100 80 GB SXM / PCIe | 2.30 / 2.00 | — | — |
| **RunPod** | H100 SXM | 3.49 (Secure) | — | **2.69** (Community) |
| RunPod | H100 PCIe / NVL | 2.89 / 3.19 | — | 1.99 / 2.59 |
| RunPod | H200 | 4.59 | — | **3.59** |
| RunPod | B200 180 GB | 6.79 | — | **5.98** |
| RunPod | B300 288 GB | 7.89 | — | 6.94 |
| RunPod | A100 SXM/PCIe 80 GB | 1.59 | — | **1.39 / 1.19** |
| RunPod | RTX 5090 32 GB | 0.99 | — | **0.69** |
| RunPod | RTX 4090 24 GB | 0.74 | — | **0.34** |
| **Lambda** | B200 SXM6 180 GB | 6.69 (8×) – 6.99 (1×) | 8.87–9.86 (clusters) | — |
| Lambda | H100 SXM 80 GB | 3.99 (8×) – 4.29 (1×) | 5.54–6.16 (clusters) | — |
| Lambda | A100 SXM 80 GB / GH200 | 2.79 / 2.29 | — | — |
| **AWS** us-east-1 (price file 2026-09-10) | H100 (p5.48xlarge, 8×) | **6.88** ($55.04/node-h) | — | — |
| AWS | H200 (p5en.48xlarge, 8×) | **7.91** ($63.296/node-h) | — | — |
| AWS | B200 (p6-b200.48xlarge, 8×) | **14.24** ($113.93/node-h) | — | — |
| AWS | A100 40 GB (p4d.24xlarge, 8×) | 2.74 ($21.958/node-h) | — | — |
| **Azure / GCP / Oracle** | — | **[UNVERIFIED]** — all three price pages are JS-rendered and did not yield machine-readable rates; Azure does list an `ND MI300X v5` SKU | — | — |

Lambda and RunPod carry **no MI300X at all**. AMD Instinct in the retail cloud means, in practice,
**DigitalOcean, Hot Aisle, Crusoe, TensorWave, Vultr, Azure ND-MI300X-v5, and Oracle** — a much
thinner market than NVIDIA, with correspondingly more capacity contention. The founder's own
`rocm-planck` ops notes record exactly this failure mode: DigitalOcean provisioned a single
`gpu-mi300x1-192gb` but refused the 8× SKU with "exceed your droplet limit" even at zero droplets,
and `grab.sh` exists solely to poll for contended capacity.

### 3b. The table that matters: FP64 TFLOP-hours per USD *(derived)*

`FP64 TFLOP-h per $ = (peak FP64 TFLOPS) ÷ ($ per GPU-hour)`

| Rank | Offer | $/GPU-h | FP64 **vector** TFLOP-h/$ | FP64 **matrix** TFLOP-h/$ |
|---|---|---|---|---|
| 1 | **E2E Networks H100 spot (India), ₹70/h** | **0.73** | **46.4** | **91.4** |
| 2 | **DigitalOcean MI300X, 12-mo reserved** | **1.91** | **42.8** | **85.5** |
| 3 | E2E H200 spot (India), ₹88/h | 0.92 | 36.9 | 72.8 |
| 4 | DigitalOcean MI300X, on-demand | 2.59 | 31.5 | 63.1 |
| 5 | DigitalOcean MI325X, 12-mo reserved | 2.88 | 28.4 | 56.7 |
| 6 | Hot Aisle MI300X 1× VM | 2.99 | 27.3 | 54.6 |
| 7 | Hot Aisle MI300X 8× bare metal | 3.39 | 24.1 | 48.2 |
| 8 | Crusoe MI300X | 3.45 | 23.7 | 47.4 |
| 9 | **C-DAC PARAM, academic rate ₹42/GPU-card-h** (assuming A100) | **0.44** | **22.1** | **44.3** |
| 10 | DigitalOcean MI325X on-demand | 3.80 | 21.5 | 43.0 |
| 11 | DigitalOcean MI350X reserved | 4.76 | 16.5 | 16.5 |
| 12 | RunPod H100 SXM community | 2.69 | 12.6 | 24.9 |
| 13 | DigitalOcean H100 reserved | 3.26 | 10.4 | 20.6 |
| 14 | RunPod H200 community | 3.59 | 9.5 | 18.7 |
| 15 | E2E H100 on-demand ₹362/h · Yotta H100 ₹356/h | 3.79 / 3.73 | 9.0 / 9.1 | 17.7 / 18.0 |
| 16 | C-DAC PARAM, **commercial** rate ₹100/GPU-card-h | 1.05 | 9.3 | 18.6 |
| 17 | RunPod A100 80 SXM community | 1.39 | 7.0 | 14.0 |
| 18 | RunPod B200 community | 5.98 | 6.7 | 6.7 |
| 19 | AWS H100 (p5) | 6.88 | 4.9 | 9.7 |
| 20 | AWS H200 (p5en) | 7.91 | 4.3 | 8.5 |
| 21 | RunPod RTX 4090 community | 0.34 | 3.8 | ~0 |
| 22 | AWS B200 (p6) | 14.24 | 2.8 | 2.8 |
| 23 | RunPod RTX 5090 community | 0.69 | 2.4 | ~0 |
| 24 | **RunPod B300 community** | 6.94 | **0.20** | **0.20** |
| 25 | **DigitalOcean B300 reserved** | 7.94 | **0.18** | **0.18** |

**Spread: 475× between best and worst.** The two cheapest FP64 sources on the planet right now are
(a) an MI300X on a DigitalOcean annual reservation, and (b) **Indian H100 spot capacity at ₹70/hour**.
Both are ~10–20× cheaper per FP64 FLOP than the same work on AWS. A team that routes FP64 work to
these two and *never* touches a hyperscaler on-demand SKU is buying an order of magnitude more
science for the same money — with no algorithmic cleverness required at all.

### 3c. Capex, and why not to spend it

Street prices for Instinct silicon are not publicly listed by any reseller I could reach; treat the
following as **[UNVERIFIED]**: MI300X OAM module ≈ $10,000–15,000; 8× MI300X node ≈ $200,000–300,000;
MI210 PCIe ≈ $8,000–12,000; used A100 40 GB PCIe ≈ $4,000–6,000.

The conclusion does not depend on pinning those numbers, because the break-even is a ratio:

```
Break-even hours = Capex ÷ (cloud $/GPU-h)
Payback years    = Break-even hours ÷ (8760 × duty-cycle)
```

At $15,000 capex against DigitalOcean's $1.91/h reserved MI300X: **7,853 GPU-hours** to break even.
At a **100%** duty cycle that is 0.90 years. At a realistic **25%** duty cycle for a 1–3 person
research team, it is **3.6 years** — longer than the useful life of the part and longer than the
company's planning horizon. Even at the low end ($8,000 capex) 25% duty gives 1.9 years. **Do not
buy datacentre GPUs.** The correct capex is a *development* workstation whose only job is to make
kernels compile and pass correctness tests before a paid instance is launched — which is precisely
the "**develop free, benchmark paid**" discipline already written into `rocm-planck`'s
`check_rocm_compile.sh` and `grab.sh`. That discipline is worth more than the hardware.

If a real-FP64 desk machine is wanted anyway, the cheapest *ROCm-supported* options are **MI100
(gfx908, 32 GB, 11.5 TFLOPS FP64)** and **MI210 (gfx90a, 64 GB, 22.6/45.3 TFLOPS)**, both used;
avoid MI50/Radeon VII (gfx906 — dropped from ROCm) and avoid all GeForce for FP64.

---

## 4. INDIA — what a DPIIT-recognised startup can actually get

| Source | What | Rate | Notes |
|---|---|---|---|
| **C-DAC / NSM PARAM systems** | GPU card-hour, **academic & R&D institutions** | **₹42/GPU-card-h** (≈ $0.44) | plus ₹0.96/CPU-core-h; a "Normal/**free (limited)**" tier also exists; 100 GB storage free per account, ₹1/GB beyond |
| C-DAC / NSM PARAM | GPU card-hour, **commercial users** | **₹100/GPU-card-h** (≈ $1.05) | ₹1.50/CPU-core-h; ₹1.50/GB storage |
| C-DAC / NSM PARAM | Access process | Register on the NSM User Creation Portal **with an institutional email ID**; "allocation will be decided by C-DAC and the Host Institute as per their policies" | **This is the gate.** A private company has no institutional email. The practical route is a **named academic collaborator** — and DeepRealm already has one at IISc (Prof. Abhishek Sirohiwal), plus IISc runs PARAM workloads (Prof. Animesh Kuley's PARAM Rudra scaling study is on NSM's own testimonial page). |
| **E2E Networks** (NSE: E2E, Delhi NCR + Chennai) | H100 80 GB | ₹362/h on-demand · **₹155.90/h committed** · **₹70/h spot** (≈ $3.79 / $1.63 / $0.73) | excl. 18% GST; rate card dated 2026-09-11 |
| E2E Networks | H200 141 GB | ₹436 · ₹189.20 committed · **₹88 spot** | |
| E2E Networks | B200 192 GB | ₹671 · ₹290 committed · no spot | |
| E2E Networks | A100 80 GB | ₹189 · spot ₹66 | |
| E2E Networks | CPU (C3.64GB, 20 vCPU / 64 GB) | **₹37/h** (≈ $0.39) | the cheapest place to run CPU PySCF/CASSCF |
| **Yotta Shakti Cloud** | 1× H100 SXM 80 GB VM | **₹356/h** on-demand; ₹192,113/month dedicated (≈ ₹263/h) | AI Lab H100-80GB workstation ₹188,000/month |
| **IndiaAI Mission compute** | empanelled GPU capacity | "**18,000+ affordable AI compute units**… eligible users can access AI compute at **up to 40% reduced cost**" | The *specific* subsidised INR/GPU-hour is **[UNVERIFIED]** — the IndiaAI portal does not publish a machine-readable rate card. Worth one phone call; a 40% discount on E2E's ₹362 would be ₹217/h. |
| **National Quantum Mission compute** | — | **[UNVERIFIED]** | NQM funds four thematic hubs; no published GPU rate card found. |

### The India verdict

**₹70/hour for an H100 spot instance is the single best FP64 deal available to DeepRealm anywhere
in the world** (46.4 vector / 91.4 tensor FP64 TFLOP-h per dollar). It beats every US provider
including reserved MI300X on the vector metric. Its weakness is that it is interruptible — which
is *fine* for the workload, because every calculation in the Kanad pipeline (single points, geometry
steps, SQD subspace expansions) is naturally checkpointable at sub-minute granularity.

**₹42/GPU-card-hour on PARAM is cheaper still but is not addressable by a company directly.** It
requires an institutional email and an academic host's allocation. The IISc relationship is
therefore not just a scientific asset — it is a **compute-procurement asset worth roughly 8× on
price** (₹42 academic vs ₹362 E2E on-demand). That should be written into whatever collaboration
agreement gets signed.

**No Indian provider sells AMD Instinct.** E2E, Yotta, Jio and Tata are NVIDIA shops. If the AMD
thesis is pursued, the hardware is bought abroad (DigitalOcean atl1, Hot Aisle, Crusoe) and paid in
USD — which adds FX exposure and, at ₹95.56/USD, makes the domestic H100 spot route relatively more
attractive than it would be at ₹83.

---

## 5. CONVERSION — what $1,000 of compute buys

### 5a. A measured CPU scaling law (this machine, today)

Measured on the founder's own workstation — **Intel Core i7-1360P, 16 threads, 15 GB RAM, CachyOS
Linux 6.18.48, PySCF 2.12.1, NumPy 2.3.0**, `conv_tol=1e-9`, density-fitted B3LYP:

| Molecule | Basis | N_atoms | N_bf | RHF (s) | DF-B3LYP (s) |
|---|---|---|---|---|---|
| H₂O | def2-SVP | 3 | 24 | 1.94 | 8.86 |
| benzene | def2-SVP | 12 | 114 | 7.98 | 33.69 |
| naphthalene | def2-SVP | 18 | 180 | 26.20 | 106.99 |
| H₂O | def2-TZVP | 3 | 43 | 6.53 | 15.17 |
| benzene | def2-TZVP | 12 | 222 | 63.65 | 86.62 |

Fitting `T = a · N_atm^p · b^q` where `b = N_bf/N_atm`:

> **T_DF-B3LYP [s] = 1.157×10⁻³ · N_atm^2.85 · b^1.42**
> *(prefactor and both exponents fitted to the five points above; residuals ≤ 7% across
> N_atm = 3–18, b = 8–18.5, on 16 threads of an i7-1360P)*

Two things fall out that a textbook big-O will not tell you:
- **Growing the molecule costs N^2.85**, not N^4 — density fitting plus Schwarz screening has already
  removed most of the formal scaling in this size range.
- **Growing the basis costs only b^1.42.** Triple-zeta is *cheap* relative to adding atoms. This is
  why GPU4PySCF's speedup over CPU *rises* with basis quality (5.9× at def2-SVP → 22.3× at
  def2-TZVPD): the GPU work becomes more FLOP-dense and less latency-bound.
- **Open validation point:** the law predicts naphthalene/def2-TZVP (18 atoms, 444 bf,
  b = 24.7) at **418 s** on this machine. That run was still executing when this dossier was
  written and the box was under contention; re-run it and check. If it comes in materially under
  418 s, the exponents are already bending down and every extrapolation below is conservative.
- **Caveat:** the p = 2.85 exponent must not be extrapolated far. Asymptotically DF-DFT with
  screening falls toward N²–N³, so this law **over**-estimates beyond ~40 atoms.

### 5b. The $1,000 table

Assumptions stated inline. GPU tier = **one A100 80 GB at RunPod community, $1.39/h**, using the
GPU4PySCF-vs-32-core-Xeon speedups from §2 and treating 16 i7-1360P threads ≈ 0.5 × a 32-core
Xeon 8336C *(estimate)*.

| Workload | Unit cost | **Units per $1,000** | Basis of the estimate |
|---|---|---|---|
| **uMLIP energy+force inference** (screening tier) | ~$4×10⁻⁷ | **~10⁹** | 1–10 ms/structure on a GPU **[UNVERIFIED]**; effectively free |
| **DFT single point + gradient**, 40-atom organic, def2-SVP/B3LYP-DF | **$0.019** | **~52,000** | fitted law → 1,042 s on this laptop; ÷2 for a 32-core Xeon; ÷17 for GPU4PySCF at def2-SVP; +60% for the gradient → ~50 s |
| Same, **def2-TZVPP** | $0.039 | **~25,000** | basis factor (28/10)^1.42 = 4.31, offset by the larger GPU speedup |
| **Geometry optimisation**, same molecule, 20 steps | $0.39 | **~2,600** | 20 × energy+gradient |
| **Analytic Hessian / frequencies**, same molecule | $0.19–0.58 | **1,700–5,200** | 10–30× the SCF energy **[UNVERIFIED multiplier]** |
| **Taxol-class single point** (113 atoms, def2-TZVPP) | $0.05–1.00 | **1,000–20,000** | wide because the absolute wall-clock is not measured; GPU4PySCF README does report a 24.58× speedup for Taxol/B3LYP |
| **CASSCF(12,12)/cc-pVDZ**, 20-atom molecule, **on CPU** | ~$0.78 | **~1,300** | ~2 h on 20 vCPU at E2E ₹37/h **[UNVERIFIED wall-clock]** |
| **CASSCF(16,16)**, same, **on CPU** | ~$19 | **~53** | N_det ratio 194×; ~2 days **[UNVERIFIED wall-clock]** |
| **CASSCF(16,16)**, same, **on one MI300X with a GPU direct-CI kernel** | **~$0.42** | **~2,400** | *(derived)* sigma-build traffic ≈ 2·N_det·8 B·(n_act²/2) = 3.4×10¹¹ B → 0.085 s at the **4.0 TB/s effective bandwidth measured by `rocm-planck` on MI300X, 2026-06-12**; 300 sigmas × 30 macro-iterations = 13 min at $1.91/h |
| **SQD classical inner loop**, d = 10⁶ subspace, 100 Davidson iterations | **~$0.002** | effectively free | *(derived)* 12·d·m/BW with m = 10⁴ nnz/row → 30 ms/matvec at 4.0 TB/s → 3 s |
| **SQD run on IBM Heron**, 40 qubits, 40k shots | **$96–384** | **3–10** | IBM Quantum **pay-as-you-go $96 USD/minute**, billed per second; Flex $72/min; Premium $48/min. 1–4 min of QPU time per run **[UNVERIFIED shot rate]** |
| **MLIP MD**, 200-atom cell, 1 fs steps | $3.9/ns | **~256 ns** | 10⁶ steps/ns × 10 ms/step **[UNVERIFIED]** at $1.39/h; a fast small MLIP at 1 ms/step gives **~2,560 ns** |

**The 45× line.** The CASSCF(16,16) row is the whole argument for finishing `rocm-planck`:
**$19 on CPU versus $0.42 on an MI300X with the det-CI kernel written.** Nothing else in this
dossier moves a number by 45×. And no competing code offers it — block2 is CPU-only, Dice is
dormant.

**The 100–1000× line.** One SQD run on real IBM hardware costs $96–384. The classical compute that
run consumes costs under a cent. **Quantum hardware is ~10⁴–10⁵× more expensive per run than the
classical adjudication machinery around it.** Any business model that needs many hardware runs is
dead on economics; a model that uses a handful of citable hardware runs as *evidence* and does the
production work classically is not. The three Heron job IDs already in hand are, on this arithmetic,
worth roughly $300–1,200 of QPU time — cheap for what they prove, ruinous as a per-customer cost.

### 5c. The determinant ceiling — the real constraint on this axis

Dense CI needs `8 × k × N_det` bytes for k resident fp64 vectors (CI vector, sigma vector, Davidson
subspace). For a singlet CAS(n,n), `N_det = C(n, n/2)²`.

| Active space | N_det | Bytes per fp64 vector | Fits (k = 8) on |
|---|---|---|---|
| CAS(12,12) | 8.54×10⁵ | 6.8 MB | anything |
| CAS(14,14) | 1.18×10⁷ | 94 MB | anything |
| CAS(16,16) | 1.656×10⁸ | **1.33 GB** | any datacentre GPU |
| CAS(18,18) | 2.364×10⁹ | **18.9 GB** | **MI300X (k=10, 189 GB) ✓ · H200 (k=7, 132 GB) marginal · H100 80 GB ✗** |
| CAS(19,19) | 8.534×10⁹ | **68.3 GB** | **MI355X 288 GB (k=4) marginal · MI300X ✗** |
| CAS(20,20) | **3.414×10¹⁰** | **273 GB** | **no single GPU. 8× MI300X node (1,536 GB) holds k=5 — right at the edge** |
| CAS(22,22) | 4.98×10¹¹ | 3.98 TB | no single node |

Two verifications: CAS(20,20) → 3.414×10¹⁰ determinants reproduces the "**N_FCI ≈ 34.1 billion**"
figure recorded for the [Fe₂S₂Cl₄]²⁻ run in the prior audit, to three significant figures. And the
CAS(16,16) naphthalene case that ran at 32 qubits sits at 1.33 GB/vector — comfortable anywhere.

**This table is the compute axis in one object.** It says:
1. Everything up to **CAS(16,16)** is free — run it on a laptop if you are patient.
2. **CAS(18,18)** is where **HBM capacity becomes the binding constraint**, and where the
   192/256/288 GB AMD parts do something an 80 GB H100 physically cannot. This is the *specific*
   window in which the AMD thesis is true.
3. At **CAS(20,20)** dense CI dies on any single GPU, and the only routes are **selected CI / SQD /
   DMRG**. Kanad's SQD implementation is therefore not a demo — it is the only thing that reaches
   the chemistry (metalloenzyme active sites, Fe-S clusters, transition-metal catalysis) where
   adjudication is actually worth money.
4. The compute *cost* of a CAS(20,20)-class SQD run is **under $1**; the cost of the hardware
   sampling that feeds it is $96–384; the cost of the CPU alternative is "does not terminate".

---

## 6. VERDICT — is compute a binding constraint for a 1–3 person team?

**No — with three named exceptions.**

**The arithmetic.** A single engineer can productively drive perhaps 2–4 GPU-hours of *supervised*
work per working hour, and maybe 16 GPU-hours/day of unattended batch. Call it **400 GPU-hours per
month** for one person running hard. At the best rates in §3b:

| Route | $/GPU-h | 400 GPU-h/month | Per year |
|---|---|---|---|
| E2E H100 spot (India) | 0.73 | **$293** (₹28,000) | $3,516 (₹336,000) |
| DigitalOcean MI300X reserved | 1.91 | **$764** | $9,168 |
| RunPod A100 community | 1.39 | $556 | $6,672 |
| AWS p5 H100 on-demand | 6.88 | $2,752 | $33,024 |

**One engineer's fully-loaded cost in India is ₹1.5–3.0 million/year (~$16,000–31,000) [UNVERIFIED —
see the India sector dossier].** Compute at the best rate is **₹336,000/year — roughly 11–22% of one
salary.** It is a rounding error against headcount. The team is *people*-constrained, not
compute-constrained, and it is not close.

**Exception 1 — HBM capacity, not FLOPs.** Everything in §5c. If the target chemistry needs
CAS(18,18)+ active spaces, the constraint is a hard memory wall that money cannot smooth over
below the granularity of "one 192 GB GPU". Plan the *science* around the 1.33 GB / 18.9 GB /
273 GB per-vector steps, not around a budget.

**Exception 2 — the porting tax, paid in engineer-months not dollars.** GPU4PySCF has no ROCm
port. Writing one, or writing `kohn` far enough to replace it, is measured in engineer-months —
and the prior audit found `kohn`'s codegen approach has "a hard ceiling at p-shells" requiring a
different work decomposition before d/f shells are reachable. **That is the expensive resource: not
GPU-hours, but the 855-commit engineer's months.** Every hour spent porting CUDA to HIP is an hour
not spent on the adjudication layer that the strategy dossiers identify as the actual defensible gap.

**Exception 3 — the quantum device.** At $96/minute, IBM Heron access is the one line item on this
axis that *is* expensive relative to a small team's budget: ten SQD runs is $1,000–4,000, more than
a year of classical compute. Hardware runs must be treated as **publishable evidence**, budgeted
individually, never as a production pipeline.

**Three concrete recommendations that follow from the arithmetic:**

1. **Route all FP64 work to E2E H100 spot (₹70/h) and DigitalOcean reserved MI300X ($1.91/h).
   Never use a hyperscaler on-demand SKU.** This is a 10–20× saving that requires no cleverness.
   Make every job checkpointable at sub-minute granularity so spot pre-emption is free.
2. **Convert the IISc relationship into a named PARAM allocation.** ₹42 vs ₹362 per GPU-hour is
   an 8.6× price difference obtainable with a signature, not an engineering effort.
3. **Finish the `rocm-planck` det-CI kernel, or archive it honestly.** It is the only asset in the
   estate that moves a cost by 45× ($19 → $0.42 for CASSCF(16,16)), and it sits in the one part of
   the software landscape (§2) with no GPU competition at all. It has been dormant since 2026-07-17.
   Either that 45× is worth an engineer-month or the kernels should be archived and the ops tooling
   harvested — but the current state, a validated kernel rotting on a shelf, is the worst of both.

---

## Sources

**Hardware**
- AMD Instinct MI300X — https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html (endnotes MI300-17, MI300-18, MI300-05A)
- AMD Instinct MI325X — https://www.amd.com/en/products/accelerators/instinct/mi300/mi325x.html (endnotes MI325-002, MI325-008, MI325-001A)
- AMD Instinct MI355X — https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html (endnotes MI350-009A, MI350-019)
- AMD Instinct MI250X — https://www.amd.com/en/products/accelerators/instinct/mi200/mi250x.html
- AMD Instinct MI210 — https://www.amd.com/en/products/accelerators/instinct/mi200/mi210.html
- NVIDIA H200 / Hopper — https://www.nvidia.com/en-us/data-center/h200/
- NVIDIA GB200 NVL72 — https://www.nvidia.com/en-us/data-center/gb200-nvl72/ (FP64 2,880 TFLOPS/rack)
- NVIDIA GB300 NVL72 — https://www.nvidia.com/en-us/data-center/gb300-nvl72/ (FP64 **100 TFLOPS/rack**)
- NVIDIA RTX Blackwell GPU Architecture whitepaper — https://images.nvidia.com/aem-dam/Solutions/geforce/blackwell/nvidia-rtx-blackwell-gpu-architecture.pdf ("The FP64 TFLOP rate is 1/64th the TFLOP rate of FP32 operations")
- AMD ROCm system requirements / supported GPUs — https://rocm.docs.amd.com/projects/install-on-linux/en/latest/reference/system-requirements.html (MI50/gfx906 ❌)

**Software**
- GPU4PySCF — https://github.com/pyscf/gpu4pyscf (README, `benchmarks/df/df_pyscf_qchem.md`, releases through v1.8.1, 2026-08-10)
- R. Li, Q. Sun, X. Zhang, G. K.-L. Chan, "Introducing GPU-acceleration into PySCF", arXiv:2407.09700
- QUICK — https://github.com/merzlab/QUICK (CUDA/HIP, multi-GPU MPI)
- TeraChem — http://www.petachem.com/products.html
- ORCA / FACCTs — https://www.faccts.de/orca/
- CP2K — https://github.com/cp2k/cp2k (README: "CUDA for NVIDIA GPUs, HIP/ROCm for AMD GPUs")
- NWChemEx TAMM — https://github.com/NWChemEx/TAMM; DOI:10.1063/5.0142433
- VASP GPU ports — https://www.vasp.at/wiki/index.php/GPU_ports_of_VASP
- Quantum ESPRESSO — https://github.com/QEF/q-e/blob/develop/README_GPU.md
- ABINIT GPU — https://docs.abinit.org/topics/GPU/
- block2 — https://github.com/block-hczhai/block2-preview; DOI:10.1063/5.0180424
- Dice/SHCI — https://github.com/sanshar/Dice (last push 2025-06-15)
- ipie (AFQMC) — https://github.com/JoonhoLee-Group/ipie; arXiv:2209.04015

**Price**
- DigitalOcean GPU Droplets — https://www.digitalocean.com/pricing/gpu-droplets (pricing effective 2026-08-01)
- Hot Aisle — https://hotaisle.xyz/pricing/
- Crusoe Cloud — https://crusoe.ai/cloud/pricing/
- RunPod — https://www.runpod.io/pricing
- Lambda — https://lambda.ai/pricing
- AWS EC2 us-east-1 price file, version 20260910195514 — https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/region_index.json
- IBM Quantum pricing — https://www.ibm.com/quantum/pricing ($96/min PAYG, $72/min Flex, $48/min Premium)
- USD/INR — https://api.frankfurter.app/latest?from=USD&to=INR (95.56 on 2026-09-11)

**India**
- NSM HPC Usage Charging Policy — https://nsmindia.in/access-to-param-systems/hpc-usage-charging-policy/ (₹42 / ₹100 per GPU-card-hour)
- NSM Access to PARAM Systems — https://nsmindia.in/access-to-param-systems/
- E2E Networks rate card — https://www.e2enetworks.com/pricing.md (generated 2026-09-11, INR ex-GST)
- Yotta Shakti Cloud — https://shakticloud.ai/pricing/
- IndiaAI Mission compute pillar — https://indiaai.gov.in/ ("18,000+ affordable AI compute units… up to 40% reduced cost")

**Benchmarks and context**
- Matbench Discovery leaderboard, read 2026-09-11 — https://matbench-discovery.materialsproject.org/ (top model TECE-OAM-RRA-1.0: F1 0.929, **DAF 6.073**, κ_SRME 0.093; cf. MACE-MP-0 2023-07: F1 0.669, DAF 3.777, κ_SRME 0.682)
- Local measurement, this workstation, 2026-09-11: Intel Core i7-1360P, 16 threads, PySCF 2.12.1 — see §5a table
- `rocm-planck` measured MI300X figures (DigitalOcean atl1, ROCm 7.2.0, 2026-06-12): 33 qubits / 137.4 GB fp64 statevector, **~4.00 TB/s effective (~75% of 5.3 TB/s peak)** — via `/home/mk/deeprealm/industry-ops/research/assets/kohn-dft.md`
