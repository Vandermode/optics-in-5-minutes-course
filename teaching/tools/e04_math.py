"""First-order coherence uses U_i U_j* throughout E04 (matching the lab matrix)."""
import e04_equations as eq
from course_math import derivation, disclosure, display, equation, inline, symbol, words as w

VISIBILITY = r"V=\frac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}}"
SPECKLE = r"C=\frac{\sigma_I}{\langle I\rangle}"


def paragraph(en, zh):
    return f'<p>{w(en, zh)}</p>'


def intro():
    camera = eq.camera("camera-terms")
    labels = '<div class="math-key">' + "".join([
        symbol(r"\bgterm{I_1+I_2}", w("Background", "背景强度"),
               w(r"Block one beam at a time. The two readings add to this background, in the same intensity units as \(I\).", r"轮流挡住一束光。两次读数相加就是背景，与 \(I\) 的强度单位相同。")),
        symbol(r"\signal{\Gamma_{12}}", w("Field correlation", "光场相关"),
               w(r"\(\Gamma_{12}=\langle U_1 U_2^*\rangle\). The star takes the complex conjugate, so the product measures a phase difference. Its real part, \(\operatorname{Re}\Gamma_{12}\), changes the camera reading. Both have intensity units.",
                 r"\(\Gamma_{12}=\langle U_1 U_2^*\rangle\)。星号表示取复共轭，因此乘积保留的是两束光的相位差。它的实部 \(\operatorname{Re}\Gamma_{12}\) 影响相机读数，两者的单位都与光强相同。")),
        symbol(r"\langle\,\cdot\,\rangle", w("Average", "平均"),
               w("Average over the exposure. For a stationary, ergodic source, a sufficiently long exposure estimates the statistical average.",
                 "对曝光时间取平均。对于平稳且遍历的光源，只要曝光足够长，这个值就能估计统计平均。")),
    ]) + '</div>'
    return (paragraph(r"At one pixel, two beams with the same polarization have complex fields \(U_1\) and \(U_2\). The fields add. The camera squares the magnitude of their sum and averages it over the exposure.",
                      r"在同一个像素处，用 \(U_1\) 和 \(U_2\) 表示两束偏振相同的光的复光场。光场先相加，相机记录叠加场的模平方在曝光时间内的平均值。")
            + equation(w("What does the camera measure?", "相机测到了什么？"), camera + labels,
                       w("The background stays fixed as you scan the phase. The interference cross term makes the pixel brighter or darker. If the relative phase samples a full turn uniformly, the cross term averages to zero.",
                         "扫描相位时，背景保持不变。干涉交叉项决定这个像素比背景更亮还是更暗。如果相对相位均匀扫过一整圈，交叉项的平均值就是零。"))
            + eq.interference_explorer()
            + equation(w("How much contrast survives?", "条纹还能有多清楚？"),
                       paragraph(r"Scan the phase and record the brightest and darkest intensities, \(I_{\max}\) and \(I_{\min}\). Their difference divided by their sum is the fringe visibility \(V\). The factor \(|\gamma_{12}|\) measures how strongly the fields are correlated on a scale from zero to one.",
                                 r"扫描相位，记下最亮和最暗时的强度 \(I_{\max}\) 和 \(I_{\min}\)。两者之差除以两者之和，就是条纹可见度 \(V\)。因子 \(|\gamma_{12}|\) 表示两束光场的相关程度，取值从零到一。")
                       + eq.measured_visibility() + eq.visibility("visibility-factors")
                       + disclosure(w("Where the beam-balance factor comes from", "亮度不平衡的修正因子从哪里来"),
                                    paragraph(r"Divide the field correlation by the geometric mean of the two intensities to get the dimensionless degree of coherence, \(\gamma_{12}\). In a phase scan the interference term reaches the same magnitude with opposite signs at the bright and dark fringes.",
                                              r"把光场相关除以两束光强度的几何平均，得到无量纲的相干度 \(\gamma_{12}\)。扫描相位时，亮纹和暗纹的干涉项大小相同，符号相反。")
                                    + eq.normalized_correlation("normalize-fields") + display(r"I_{\max,\min}=I_1+I_2\ \pm 2|\Gamma_{12}|")),
                       w(r"Equally bright, polarization-matched beams give \(V=|\gamma_{12}|\). Dimming one beam also lowers visibility, even if the two fields remain perfectly coherent.",
                         r"两束光等强、偏振相同时，\(V=|\gamma_{12}|\)。即使它们一直完全相干，单独调暗其中一束也会让条纹变浅。"))
            + paragraph("Try changing the brightness or phase in the experiment below. The spectrum walkthrough shows what changes when one beam takes a longer path.", "在下方实验里试着改变亮度或相位。要看一束光多走一段路会发生什么，可以打开光谱推导。")
            + f'<a href="#guide-spectrum">{w("Follow the spectrum derivation →", "逐步看懂光谱推导 →")}</a>')


def spectrum_steps():
    steps = [
        (w("Delay one copy of a wave", "让一份光场多走一段路"),
         display(r"\tau=\frac{\Delta L}{c}", r"\Delta\phi=2\pi\nu\tau"),
         w(r"A path difference \(\Delta L\) gives a delay \(\tau\), where \(c\) is the speed of light in vacuum. A frequency \(\nu\) runs through \(\nu\tau\) cycles in that time. Compare the original field with its delayed copy and this becomes their phase difference.",
           r"真空光程差 \(\Delta L\) 对应延迟 \(\tau\)，其中 \(c\) 是真空光速。频率为 \(\nu\) 的波在这段时间里走过 \(\nu\tau\) 个周期。把原波与延迟副本比较，这就是它们相差的相位。")),
        (w("Which pairs survive the exposure?", "哪些频率配对能留在曝光结果里？"),
         eq.beat_pair(),
         w(r"Write the field as a sum of waves. Multiplying by its delayed conjugate pairs each wave with every other wave. Different frequencies beat at their difference frequency and average away over many beats. Pair a frequency with itself and the beat stops. Its power \(|a_k|^2\) and its delay phase survive.",
           r"把光场写成许多频率分量之和。乘以延迟副本的复共轭时，每个分量都会和每个分量配对。异频乘积以差频振荡，经过许多拍频周期后平均趋于零。同频分量与自身配对时，振荡消失，留下功率 \(|a_k|^2\) 和延迟带来的相位。")),
        (w("Add one arrow per frequency band", "每个小频带贡献一支箭头"),
         display(r"P_k\simeq\signal{S_\nu(\nu_k)}\,\delta\nu") + eq.spectrum_sum(False)
         + symbol(r"\signal{S_\nu}", w("Power per hertz", "每赫兹的功率"),
                  w(r"\(S_\nu(\nu_k)\) is spectral power density in watts per hertz. Multiply it by a bin width \(\delta\nu\) in hertz to get watts. This bin is one small slice of the whole spectrum.",
                    r"\(S_\nu(\nu_k)\) 是功率谱密度，单位为瓦每赫兹。乘以小频带宽度 \(\delta\nu\)（赫兹），就得到这一段频带的功率（瓦）。这个小频带只是整个光谱的一小片。")),
         w(r"The power in a small bin is its power density times its width. Use that power as the arrow length and the delay phase as its angle. At zero delay the arrows line up. Divide by their total length. The result, \(g^{(1)}(\tau)\), measures the field correlation with a delayed copy and equals one at zero delay.",
           r"频带内的功率等于功率谱密度乘以这小段带宽。用功率作箭头长度，用延迟相位作方向。把矢量和除以总长度，得到原场和延迟副本之间的归一化相关 \(g^{(1)}(\tau)\)。零延迟时箭头同向，它的值恰好为一。")),
        (w("Take the limit of narrow bins", "让每个频带越来越窄"),
         eq.spectrum_sum(True),
         w(r"The sum becomes an integral. Its rotating factor is the Fourier kernel. This is why the power spectrum determines the complex correlation of a stationary field. Its magnitude gives the fringe envelope for equal beams. A wider spread of frequencies gives a wider spread of angles at the same delay.",
           r"求和变成积分。积分中随频率旋转的因子，正是傅里叶变换的核。因此，功率谱决定平稳光场的复自相关；两束光等强且偏振匹配时，其模给出条纹包络。相同延迟下，频率分布越宽，箭头的方向就越分散。")),
    ]
    return (paragraph("Why does a Fourier transform appear when we scan the path difference? Follow one frequency through the camera average, then put all the frequencies back together.",
                      "扫描光程差时，为什么会出现傅里叶变换？先看一个频率在曝光平均后留下什么，再把所有频率的贡献加起来。")
            + derivation("spectrum-steps", steps)
            + eq.two_lines()
            + disclosure(w("See the full frequency-pair calculation", "展开完整的频率配对推导"),
                         display(r"U(t)=\sum_j a_j e^{i2\pi\nu_jt}",
                                 r"R(\tau)=\langle U(t)U^*(t-\tau)\rangle",
                                 r"=\sum_{j,k} a_j a_k^*\,e^{i2\pi\nu_k\tau}",
                                 r"\phantom{=}\quad{}\times\left\langle e^{i2\pi(\nu_j-\nu_k)t}\right\rangle_t",
                                 r"=\sum_k |a_k|^2 e^{i2\pi\nu_k\tau}", r"g^{(1)}(\tau)=R(\tau)/R(0)")
                         + paragraph("Here the discrete frequencies are distinct and the last equality takes the long-time limit. For stationary light the spectral increments at different frequencies are uncorrelated in the ensemble average. This gives the same integral for a continuous spectrum.",
                                     "离散例子中各频率互异，最后取长时间平均的极限。对平稳光场，不同频率的谱增量在系综平均下不相关，连续谱便得到同一个积分。")))


def live_equation():
    def control(tex, label, target):
        return f'<a class="math-control" href="#{target}">{inline(tex)} {label}</a>'
    controls = (control(r"\phi", w("Phase", "相位"), "phase") + control(r"I_2", w("Beam 2", "第二束光"), "balance"))
    return (f'<div id="fringe-equation" class="math-card" data-math-plot="#plots figure" hidden><h3>{w("Read the centre of the fringe plot", "读出条纹曲线中心的值")}</h3>'
            + eq.lab_equation()
            + f'<div class="math-controls">{controls}</div>'
            + paragraph(r"At zero plot phase the slider sets \(\phi\). Here \(\gamma_{\rm lab}\) is the signed product of the temporal envelope, spatial correlation and phase-jitter average. Intensities are in units of beam 1.",
                        r"在曲线横坐标为零处，相位滑块决定 \(\phi\)。这里 \(\gamma_{\rm lab}\) 是时间相干包络、空间相关与相位抖动平均的带符号乘积。强度以第一束光的强度为单位。")
            + disclosure(w("What determines the signed correlation?", "相关值的大小和符号从哪里来？"), eq.lab_correlation())
            + '<dl class="math-values">' + "".join(f'<div><dt>{label}</dt><dd data-fringe="{key}">—</dd></div>' for key,label in [
                ("background", w("Background", "背景强度")), ("interference", w("Interference term", "干涉项")),
                ("total", w("Total intensity", "总强度")), ("normalized", w("Plot value · total / background", "曲线读数 · 总强度 / 背景"))])
            + '</dl><p class="math-substitution" role="status"><span translate="no">I(0) = </span>'
            + '<span data-fringe-sum></span></p></div>')


def glossary_templates():
    entries = dict(eigenproblem=[r"A\psi=\mu\psi"], positiveSemidefinite=[r"v^\dagger Jv\ge 0\quad(\forall v)"],
                   crossTerm=[r"I=I_1+I_2",r"{}+2\operatorname{Re}\langle U_1 U_2^*\rangle"],
                   visibility=[VISIBILITY], speckle=[SPECKLE,r"C_N\simeq 1/\sqrt{N}"],
                   mutualIntensity=[r"J_{ij}=\langle U_i U_j^*\rangle"], spectralBandwidth=[r"\Delta\nu\simeq c\Delta\lambda/\lambda_0^2"],
                   coherenceLength=[r"\ell_c=c\tau_c",r"\ell_c\sim c/\Delta\nu",r"\ell_c\sim\lambda_0^2/\Delta\lambda"])
    return eq.control_units() + "".join(f'<template id="formula-{key}">{display(*rows)}</template>' for key,rows in entries.items())


def jump(target, en, zh):
    return f'<p><a href="#{target}">{w(en, zh)}</a></p>'


def theory():
    return (f'<h2>{w("Two kinds of selection, two kinds of correlation.", "两种选择，两种相关。")}</h2>'
            + paragraph(r"Temporal coherence compares a field with a delayed copy. For a Gaussian power spectrum with frequency standard deviation \(\sigma_\nu\), the phase spread grows with delay. A spectral filter reduces the frequency spread. The arrows stay aligned over a longer delay.",
                        r"时间相干性比较一个光场与它的延迟副本。若功率谱呈高斯形，频率标准差为 \(\sigma_\nu\)，则相位分散会随延迟增大。光谱滤波器缩小频率分布范围，因而箭头在更长的延迟下仍能大致同向。")
            + eq.theory_correlations()
            + jump("envelope-probe", "Change bandwidth and delay →", "调节带宽与延迟 →")
            + paragraph(r"Spatial coherence compares two positions. Each independent source point lights both slits and contributes a shifted intensity pattern. For a uniform strip of full angular width \(\Theta\), with slit spacing \(d\), wavelength \(\lambda\), and small angles, the signed correlation is",
                        r"空间相干性比较两个位置。每个独立源点都照亮双缝，贡献一套横向平移的强度条纹。设均匀条形光源的全角宽为 \(\Theta\)，缝间距为 \(d\)，波长为 \(\lambda\)。在小角度近似下，带符号的相关为")
            + eq.theory_correlations(spatial=True) + display(r"\operatorname{sinc}(x)=\frac{\sin(\pi x)}{\pi x}", r"\operatorname{sinc}(0)=1")
            + jump("uniform-source", "Test the angular average →", "检验不同角度的平均 →")
            + paragraph(r"A pinhole selects a narrower range of angles and usually discards light. A spectral filter selects frequencies. When the sinc changes sign the fringes shift by half a period; contrast can return beyond the first zero.",
                        r"针孔选择较窄的角度范围，通常会损失光通量。光谱滤波器选择频率。sinc 函数变号时，条纹平移半个周期，越过第一个零点后仍可重新出现。")
            + f'<h3>{w("Why random phase can make visible speckle.", "为什么随机相位也会产生可见散斑？")}</h3>'
            + paragraph(r"A rough wall introduces phase changes across space. If the wall and illumination stay fixed during exposure, the same paths interfere at each pixel and form stable speckle. For resolved, fully developed, single-polarization speckle, intensity contrast \(C=\sigma_I/\langle I\rangle\) is nearly one. Averaging \(N\) independent equal-weight patterns gives \(C_N\simeq 1/\sqrt{N}\). Repeating one pattern preserves its contrast. Finite sampling and correlations affect the measured value.",
                        r"粗糙表面使相位随位置变化。如果表面和照明在曝光期间保持稳定，每个像素处都有相同的路径相互干涉，形成稳定散斑。对于已分辨、充分发展、单偏振的散斑，强度对比度 \(C=\sigma_I/\langle I\rangle\) 接近一。平均 \(N\) 幅独立等权图样后，\(C_N\simeq 1/\sqrt{N}\)。反复叠加同一图样会保留其对比度，有限采样和图样间的相关性也会影响实测值。")
            + jump("speckle-average", "Compare pattern weights →", "比较图样权重 →")
            + f'<h3>{w("One matrix carries all pairwise information.", "一个矩阵记录所有两点关联。")}</h3>'
            + paragraph(r"Mutual intensity \(J_{ij}=\langle U_i U_j^*\rangle\) uses the same conjugate convention as \(\Gamma_{12}\). Its diagonal gives intensity. Its off-diagonal entries tell us which points can interfere after propagation. This Hermitian, positive semidefinite matrix has orthogonal eigenvectors (coherent modes) and nonnegative eigenvalues (mode powers). Propagate each mode and add its weighted intensity. The notebook compares this with direct source averaging and measures the error when modes are dropped.",
                        r"互强度 \(J_{ij}=\langle U_i U_j^*\rangle\) 与 \(\Gamma_{12}\) 使用相同的复共轭约定。对角元给出强度，非对角元记录哪些点在传播后能相互干涉。这个厄米半正定矩阵具有正交的本征向量（相干模式）和非负本征值（模式功率）。逐个传播模式，再将强度按功率加权求和。配套笔记本会把结果与直接对光源求平均比较，并计算截去部分模式带来的误差。")
            + jump("mode-powers", "Inspect the mode sum →", "查看各模式的强度贡献 →"))


def spectrum_width():
    return (paragraph(r"How much delay can the light tolerate? For a fixed spectral shape, doubling the frequency width \(\Delta\nu\) doubles the phase spread at any given delay. The arrows therefore reach the same cancellation at half the delay. The corresponding vacuum path difference is the coherence length.",
                      r"光能容许多大的延迟？保持谱形不变，把频率宽度 \(\Delta\nu\) 加倍，同一延迟下的相位分散也会加倍。于是只需原来一半的延迟，箭头就会抵消到原来的程度。把这个延迟换算成真空光程差，就得到相干长度。")
            + display(r"\tau_c\sim\frac{1}{\Delta\nu}", r"\ell_c=c\tau_c\sim\frac{c}{\Delta\nu}")
            + paragraph(r"Near \(\lambda_0=550\,\mathrm{nm}\), a wavelength bandwidth of \(30\,\mathrm{nm}\) gives the rough scale \(\lambda_0^2/\Delta\lambda\approx10\,\mathrm{\mu m}\). To assign a precise length, choose a spectral shape and an envelope level. Two sharp spectral lines can even give fringes that disappear and return.",
                        r"在 \(\lambda_0=550\,\mathrm{nm}\) 附近，波长带宽为 \(30\,\mathrm{nm}\) 时，粗略尺度为 \(\lambda_0^2/\Delta\lambda\approx10\,\mathrm{\mu m}\)。要给出精确长度，还需指定谱形和包络阈值。若光谱由两条窄线组成，条纹甚至会先消失再出现。")
            + disclosure(w("Work out the Gaussian example", "算一遍高斯光谱的例子"),
                         paragraph(r"The power spectrum is Gaussian in frequency, with full width at half maximum \(\Delta\nu\) and centre \(\nu_0\). For a narrow optical band the Gaussian may be extended over all frequency offsets. Its Fourier transform gives a Gaussian envelope.",
                                   r"功率谱在频率域为高斯形，半高全宽为 \(\Delta\nu\)，中心频率为 \(\nu_0\)。在窄带光学近似下，可把高斯形延伸到所有频率偏移。傅里叶变换后，包络也为高斯形。")
                         + eq.gaussian_spectrum() + eq.gaussian_envelope() + eq.gaussian_length()
                         + paragraph(r"Set the envelope to \(1/e\) and take the positive path difference. For \(\Delta\lambda\ll\lambda_0\), use \(\Delta\nu\simeq c\,\Delta\lambda/\lambda_0^2\). This gives \(\ell_e=5.34\,\mathrm{\mu m}\) for the example above. The full lab uses the standard deviation instead, with \(\Delta\nu=2\sqrt{2\ln 2}\,\sigma_\nu\).",
                                     r"令包络降到 \(1/e\)，取正的光程差。当 \(\Delta\lambda\ll\lambda_0\) 时，用 \(\Delta\nu\simeq c\,\Delta\lambda/\lambda_0^2\) 换算，可得上例的 \(\ell_e=5.34\,\mathrm{\mu m}\)。下方完整实验的滑块用标准差表示带宽，二者满足 \(\Delta\nu=2\sqrt{2\ln 2}\,\sigma_\nu\)。"))
            + paragraph("The experiment uses equal beam powers, matched polarization and a single spatial mode. Under these conditions the fringe visibility follows the magnitude of the temporal correlation.",
                        "实验使用等功率、偏振匹配且处于同一空间模式的两束光。这时条纹可见度等于时间自相关的模。"))


# Inputs shared with notebooks, the preparation guide, and existing UI labels.
# Keep these plain-text sources usable there; typeset their mathematical spans
# only in E04's localized web text. New math is authored directly in LaTeX.
SHARED_NOTATION = {
    "|u₁ + u₂|²": r"|U_1+U_2|^2", "Av = λv": r"Av=\lambda v",
    "V = 0.5": r"V=0.5", "|γ| = 0.5": r"|\gamma_{12}|=0.5", "|γ|": r"|\gamma_{12}|",
    "N = 1, 4, 16, 64": r"N=1,4,16,64", "N = 1、4、16、64": r"N=1,4,16,64",
    "1/√N": r"1/\sqrt{N}", "I(0) =": r"I(0)=",
    "Δλ ≈ 30 nm": r"\Delta\lambda\simeq30\,\mathrm{nm}", "ΔL = 5 μm": r"\Delta L=5\,\mathrm{\mu m}",
    "λ₀²/Δλ": r"\lambda_0^2/\Delta\lambda", "ν − ν₀": r"\nu-\nu_0",
    "±|g⁽¹⁾|": r"\pm|g^{(1)}|", "Re g⁽¹⁾": r"\operatorname{Re}g^{(1)}",
    "1/e": r"1/e", "ℓe": r"\ell_e", "Δλ": r"\Delta\lambda", "ΔL": r"\Delta L",
}
